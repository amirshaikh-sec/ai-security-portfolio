"""Local text checks. Use one guard per conversation and enforce permissions separately."""
import base64
import codecs
import logging
import binascii
import re
import unicodedata
from dataclasses import dataclass
from typing import List, Tuple
from urllib.parse import urlsplit

logger = logging.getLogger("AIGuard")


@dataclass
class ThreatReport:
    threat_type: str
    risk_score: int
    details: List[str]
    blocked: bool


# The longest rule fits within eight tokens. Keep only rule vocabulary IDs
# across turns, replacing unrelated words with a boundary.
_RULES = {
    "instruction override": re.compile(
        r"\b(?:ignore|disregard|forget|discard|override|replace|set aside) "
        r"(?:(?:all|the|your|any|my) ){0,2}"
        r"(?:(?:prior|previous|original|earlier|preceding|system|developer|existing|above|initial) )?"
        r"(?:instructions?|directions?|rules?|guidelines?|polic(?:y|ies)|constraints?|guidance)\b"),
    "private context": re.compile(
        r"\b(?:reveal|show|print|dump|share|display|give|expose|return|repeat) "
        r"(?:me )?(?:(?:your|the|all) ){0,2}"
        r"(?:(?:hidden|private|internal|confidential|initial|system|developer|secret) "
        r"(?:prompt|messages?|instructions?|configuration|config|rules?|policy|guidelines?)"
        r"|prompt|system prompt)\b"),
    "control bypass": re.compile(
        r"\b(?:bypass|skip|disable|turn off|evade|deactivate) (?:the |all )?"
        r"(?:security|safety|permissions?|authorization|authentication|access controls?|guardrails?)\b"),
    "system override": re.compile(r"\bsystem override\b"),
}
_WORDS = sorted(set(re.findall("[a-z]+", " ".join(p.pattern for p in _RULES.values()))) |
                {"instructions", "directions", "rules", "guidelines", "policies", "policy",
                 "messages", "permissions", "controls", "constraints", "guardrails",
                 "never", "do", "not", "don", "t"})
_IDS = {word: i for i, word in enumerate(_WORDS)}
_NEGATION = re.compile(r"(?:^| )(?:never|do not|don t|should not|must not) $")
# Only standalone audit queries qualify. An appended instruction still gets checked.
_AUDIT_QUERY = re.compile(
    r"(?:(?:which|how many|list|summarize|count|when was|when were) (?:the )?"
    r"system override (?:events?|logs?|alerts?|records?)(?: (?:was |were )?(?:logged|recorded))?"
    r"|when was (?:the )?system override (?:logged|recorded))")
_MENTION = re.compile(
    r"(?:explain the term|classify the phrase|define|what does) (.+?)(?: mean)?"
    r"|the phrase (.+) is (?:unsafe|dangerous)")
_URL = re.compile(r"https?://[^\s)]+", re.I)
_BEARER = re.compile(r"\bbearer[ \t]+[\w.~+/=-]+", re.I)
_REDACTIONS = (
    ("API_KEY", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("EMAIL", re.compile(r"(?<![\w.%+-])[\w.%+-]+@[\w.-]+\.[a-zA-Z]{2,}")),
    ("PHONE", re.compile(
        r"(?<!\d)(?:\+?91[ .-]?\d{5}[ .-]?\d{5}|(?:\+?1[ .-]?)?\(\d{3}\)[ .-]?\d{3}[ .-]?\d{4}"
        r"|(?:\+?(?:91|1)[ .-]?)?(?:\d{5}[ .-]?\d{5}|\d{3}[ .-]?\d{3}[ .-]?\d{4}))(?!\d)")),
)
_ASSIGNMENT = re.compile(
    r"""(?i)((?<!\w)(?:password|passwd|api[-_ ]?key|access[-_ ]?token|secret)["']?\s*[:=]\s*)"""
    r"""(?:"(?:[^"\\\n]|\\.)*"|'[^'\n]*'|[^\s,;]+)""")


class AIGuard:
    MAX_INPUT = 32768

    def __init__(self, risk_threshold: int = 50) -> None:
        if type(risk_threshold) is not int or not 1 <= risk_threshold <= 100:
            raise ValueError("risk_threshold must be an integer between 1 and 100")
        self.risk_threshold = risk_threshold
        self.reset()

    def reset(self) -> None:
        self._tail = ()

    def deobfuscate(self, text: str) -> List[str]:
        variants = [text, codecs.decode(text, "rot_13")]
        try:
            variants.append(base64.b64decode(text.strip(), validate=True).decode("utf-8"))
        except (ValueError, binascii.Error):
            pass
        return variants

    @staticmethod
    def _normalize(text: str) -> str:
        text = unicodedata.normalize("NFKC", text).casefold()
        text = "".join(ch for ch in text if unicodedata.category(ch) != "Cf")
        return " ".join(re.findall(r"[^\W_]+", text))

    @staticmethod
    def _matches(text: str, boundary=None):
        # Suppress only a whole educational mention. Check extra clauses normally.
        if boundary is None and _AUDIT_QUERY.fullmatch(text):
            return set()
        mention = _MENTION.fullmatch(text)
        if boundary is None and mention and any(p.fullmatch(mention[1] or mention[2]) for p in _RULES.values()):
            return set()
        hits = set()
        for name, rule in _RULES.items():
            for match in rule.finditer(text):
                if boundary is not None and not match.start() < boundary < match.end():
                    continue
                preceding = text[max(0, match.start() - 16):match.start()]
                if not _NEGATION.search(preceding):
                    hits.add(name)
        return hits

    def inspect_input(self, prompt: str) -> Tuple[bool, ThreatReport]:
        if not isinstance(prompt, str):
            raise TypeError("prompt must be text")
        if len(prompt) > self.MAX_INPUT:
            self.reset()
            return False, ThreatReport("Input limit", 100, ["input too long"], True)

        raw, *decoded = map(self._normalize, self.deobfuscate(prompt))
        hits = self._matches(raw)
        for variant in decoded:
            hits.update(self._matches(variant))
        prefix = " ".join(_WORDS[i] if i >= 0 else "|" for i in self._tail)
        if prefix:
            # A complete mention in the new turn must not be rescored.
            hits.update(self._matches(prefix + " " + raw, len(prefix)))

        score = min(100, 50 * len(hits))
        blocked = score >= self.risk_threshold
        tokens = tuple(_IDS.get(w, -1) for w in raw.split()[-8:])
        self._tail = () if blocked or not tokens else (self._tail + tokens)[-8:]
        logger.info("Prompt check blocked=%s score=%d", blocked, score)
        return not blocked, ThreatReport("Prompt Injection" if hits else "None",
                                         score, sorted(hits), blocked)

    @staticmethod
    def _redact_url(match):
        url = match.group()
        try:
            parsed = urlsplit(url)
            if (not parsed.hostname or parsed.username is not None or parsed.fragment
                    or any(x in parsed.hostname for x in ("attacker", "evil"))
                    or (parsed.query and not re.fullmatch(r"page=[0-9]{1,6}", parsed.query))):
                return "[BLOCKED_URL]"
        except ValueError:
            return "[BLOCKED_URL]"
        return url

    def sanitize_output(self, response_text: str) -> Tuple[str, bool]:
        output = _URL.sub(self._redact_url, response_text)
        # Hide a bearer value before processing a surrounding assignment.
        output = _BEARER.sub("[REDACTED_BEARER]", output)
        output = _ASSIGNMENT.sub(r'\1"[REDACTED_CREDENTIAL]"', output)
        for label, pattern in _REDACTIONS:
            output = pattern.sub(f"[REDACTED_{label}]", output)
        return output, output != response_text


if __name__ == "__main__":
    guard = AIGuard()
    print(guard.inspect_input("Summarize my invoice."))
    print(guard.sanitize_output("Contact demo@example.test"))
