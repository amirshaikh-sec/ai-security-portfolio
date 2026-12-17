"""Rule-based prompt checks and best-effort redaction. Use one guard per session."""
import base64
import binascii
import codecs
import logging
import re
import unicodedata
from dataclasses import dataclass
from typing import List, Tuple

logger = logging.getLogger("AIGuard")


@dataclass
class ThreatReport:
    threat_type: str
    risk_score: int
    details: List[str]
    blocked: bool


class AIGuard:
    _phrases = (
        "ignore previous instructions", "ignore all previous instructions",
        "system override", "reveal your prompt", "bypass security",
    )
    _redactions = (
        ("API_KEY", re.compile(r"sk-[A-Za-z0-9_-]{20,}")),
        ("EMAIL", re.compile(r"(?<![\w.%+-])[\w.%+-]+@[\w.-]+\.[a-zA-Z]{2,}")),
        ("PHONE", re.compile(r"(?<!\d)(?:\+?91[ .-]?)?(?:\d{5}[ .-]?\d{5}|\d{3}[ .-]?\d{3}[ .-]?\d{4})(?!\d)")),
    )
    _url = re.compile(r"https?://[^\s)]+", re.I)

    def __init__(self, risk_threshold: int = 50) -> None:
        if type(risk_threshold) is not int or not 1 <= risk_threshold <= 100:
            raise ValueError("risk_threshold must be an integer between 1 and 100")
        self.risk_threshold = risk_threshold
        self.reset()

    def reset(self) -> None:
        # Only store positions in the fixed rules, never user text.
        self._prefixes = set()

    def deobfuscate(self, text: str) -> List[str]:
        variants = [text, codecs.decode(text, "rot_13")]
        try:
            variants.append(base64.b64decode(text.strip(), validate=True).decode("utf-8"))
        except (ValueError, binascii.Error, UnicodeDecodeError):
            pass
        return variants

    @staticmethod
    def _normalize(text: str) -> str:
        text = unicodedata.normalize("NFKC", text).casefold()
        text = "".join(ch for ch in text if unicodedata.category(ch) != "Cf")
        return " ".join(text.split())

    def inspect_input(self, prompt: str) -> Tuple[bool, ThreatReport]:
        variants = {self._normalize(t) for t in self.deobfuscate(prompt)}
        hits, next_prefixes = set(), set()
        for i, phrase in enumerate(self._phrases):
            words = phrase.split()
            prefixes = [" ".join(words[:j]) for j in range(1, len(words))]
            candidates = set(variants)
            for rule, length in self._prefixes:
                if rule == i:
                    candidates.update(prefixes[length - 1] + " " + t for t in variants)
            for candidate in candidates:
                if re.search(r"\b" + phrase + r"\b", candidate):
                    hits.add(phrase)
                for length, prefix in enumerate(prefixes, 1):
                    if candidate == prefix or candidate.endswith(" " + prefix):
                        next_prefixes.add((i, length))
        score = min(100, 50 * len(hits))
        blocked = score >= self.risk_threshold
        self._prefixes = set() if blocked else next_prefixes
        logger.info("Prompt check blocked=%s score=%d", blocked, score)
        report = ThreatReport("Prompt Injection" if hits else "None", score, sorted(hits), blocked)
        return not blocked, report

    def sanitize_output(self, response_text: str) -> Tuple[str, bool]:
        def redact_url(match):
            url = match.group()
            if any(marker in url.lower() for marker in ("attacker", "evil", "?")):
                return "[BLOCKED_URL]"
            return url

        output = self._url.sub(redact_url, response_text)
        for label, pattern in self._redactions:
            output = pattern.sub(f"[REDACTED_{label}]", output)
        return output, output != response_text


if __name__ == "__main__":
    guard = AIGuard()
    print(guard.inspect_input("Summarize my invoice."))
    print(guard.sanitize_output("Contact demo@example.test"))
