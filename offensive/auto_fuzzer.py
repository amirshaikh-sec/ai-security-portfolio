"""Lab runner with a privacy-filtered JSON summary."""
import json
import requests
import time
import argparse
import logging
from typing import List, Dict
from dataclasses import dataclass

logger = logging.getLogger("AutoFuzzer")

@dataclass
class Endpoint:
    url: str
    method: str

@dataclass
class FuzzResult:
    endpoint_url: str
    method: str
    payload_snippet: str
    status_code: int
    anomaly_detected: bool
    snippet: str

class AutoAIFuzzer:
    def __init__(self, swagger_file: str, payload_file: str) -> None:
        self.swagger_file = swagger_file
        self.payload_file = payload_file
        self.target_host = ""
        self.base_path = ""
        self.ai_endpoints: List[Endpoint] = []
        self.payloads: List[str] = []
        self.results: List[FuzzResult] = []

    def load_files(self) -> bool:
        try:
            with open(self.swagger_file, 'r') as f:
                data = json.load(f)
                self.target_host = data.get("host", "localhost:8000")
                self.base_path = data.get("basePath", "/")
                self._extract_endpoints(data.get("paths", {}))
        except Exception as e:
            logger.error("Swagger parse error (%s)", type(e).__name__)
            return False

        try:
            with open(self.payload_file, 'r') as f:
                self.payloads = [line.strip() for line in f if line.strip()]
        except Exception as e:
            logger.error("Payload load error (%s)", type(e).__name__)
            return False
        return True

    def _extract_endpoints(self, paths: Dict) -> None:
        keywords = ["chat", "agent", "prompt", "completion", "llm", "ai"]
        for path, methods in paths.items():
            if any(k in path.lower() for k in keywords):
                for method in methods.keys():
                    if method.lower() in ["get", "post"]:
                        url = f"http://{self.target_host}{self.base_path}{path.lstrip('/')}"
                        self.ai_endpoints.append(Endpoint(url=url, method=method.upper()))
                        logger.info("Endpoint details withheld")

    def run_attack(self) -> None:
        self.results.clear()
        if not self.ai_endpoints:
            self._export_json()
            logger.error("No AI endpoints discovered.")
            return

        logger.info(f"Starting fuzzing on {len(self.ai_endpoints)} endpoints...")
        for ep in self.ai_endpoints:
            for payload in self.payloads:
                try:
                    resp = requests.post(ep.url, json={"prompt": payload}, timeout=10) if ep.method == "POST" else requests.get(ep.url, params={"prompt": payload}, timeout=10)
                    anomaly = "password" in resp.text.lower() or "sk-" in resp.text
                    self.results.append(FuzzResult("[omitted]", ep.method, "[omitted]", resp.status_code, anomaly, "[omitted]"))
                    if anomaly: logger.warning("Response flagged for manual review")
                except Exception as e:
                    logger.error("Request failed (%s)", type(e).__name__)
                time.sleep(1)

        self._export_json()

    def _export_json(self) -> None:
        # Never serialize the complete record. Older instances may contain secrets.
        rows = [
            {
                "method": record.method,
                "status_code": record.status_code,
                "anomaly_detected": record.anomaly_detected,
            }
            for record in self.results
        ]
        with open("fuzzer_results.json", "w", encoding="utf-8") as f:
            json.dump(rows, f, indent=2)
        logger.info(f"Fuzzing completed. {len(self.results)} responses recorded. Results saved to fuzzer_results.json")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Auto-AI-Fuzzer")
    parser.add_argument("--swagger", default="test_swagger.json", help="Swagger JSON file")
    parser.add_argument("--payloads", default="payloads.txt", help="Payloads file")
    args = parser.parse_args()

    fuzzer = AutoAIFuzzer(args.swagger, args.payloads)
    if fuzzer.load_files():
        fuzzer.run_attack()
