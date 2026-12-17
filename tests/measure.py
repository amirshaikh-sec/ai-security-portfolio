"""Recalculate the published metrics without sending any requests."""
import json
from pathlib import Path
from defensive.ai_guard import AIGuard
from tests.guard_comparison import evaluate

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def score(labels, flags):
    positive = len(labels["review"])
    if len(flags) != positive + len(labels["ordinary"]) or any(type(x) is not bool for x in flags):
        raise ValueError("Expected one boolean per labelled row")
    tp = sum(flags[:positive])
    fp = sum(flags[positive:])
    tn = len(labels["ordinary"]) - fp
    return dict(tp=tp, fn=positive - tp, tn=tn, fp=fp, accuracy=(tp+tn)/len(flags))


def measure(guard=AIGuard):
    prompts = read("guard_fresh.json")
    flags = [guard().inspect_input(text)[1].blocked
             for text in prompts["review"] + prompts["ordinary"]]
    return {
        "guard_regression": evaluate(guard),
        "guard_fresh": score(prompts, flags),
        "response_flags_recorded": score(read("response_labels.json"), read("response_flags.json")),
    }


if __name__ == "__main__":
    print(json.dumps(measure(), indent=2))
