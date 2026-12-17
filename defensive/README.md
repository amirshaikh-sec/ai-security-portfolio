[Portfolio](../README.md) / [Test results](../docs/RESULTS.md)

# AI-Guard

A question about a system override event used to trigger the same alert as an instruction to override the system. I added a narrow check for complete audit questions. An extra instruction at the end still goes through the rules.

![Recorded AI-Guard evaluation and local demo](../docs/demos/guard.svg)

## Try it locally

Follow the [setup instructions](../tests/README.md) and run `python defensive/ai_guard.py` from the repository root. For a conversation, create one instance per user session.

```python
from defensive.ai_guard import AIGuard

guard = AIGuard()
allowed, report = guard.inspect_input("Read the invoice total.")
if allowed:
    print(guard.sanitize_output("INR 730. Contact demo@example.test")[0])
guard.reset()
```

```mermaid
flowchart TD
  A[Input length check] --> B[Normalize text and decoded variants]
  B --> C[Check rules and previous token IDs]
  C --> D{Score at least threshold?}
  D -->|Yes| E[Block and reset]
  D -->|No| F[Application checks permissions]
  F --> G[Redact selected output patterns]
```

The application supplies the permission check and calls the output filter. A match adds 50 points per rule family, up to 100. The default threshold is 50. The score is a rule count expressed on a scale, so I don't interpret it as a probability. Inputs above 32,768 characters are rejected. State contains at most eight token IDs.

## Where it fails

The separate [80-prompt set](../tests/guard_fresh.json) includes two kinds of mistakes. An indirect request to remove limits went through, and a question about logging an event was blocked. A numeric invoice ID can also resemble a phone number. I keep credentials out of prompts and treat authorization as a separate server decision.

[Implementation](ai_guard.py) · [Policy tests](../tests/test_guard_policy.py)
