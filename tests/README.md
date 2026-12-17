# Portfolio regression tests

Run `python -m unittest discover -s tests -v` from the repository root with the dependencies in requirements.txt installed. The tests use synthetic strings and temporary report files. They make no network requests.

## Scope

- **AI-Guard** checks fixed phrases and keeps at most eight vocabulary IDs across messages. Use a separate instance per conversation and call `reset()` when the conversation ends. The score is a rule count capped at 100, not a probability. The redactor covers selected formats only. Keep private values out of the model context and enforce permissions in the application.
- **Agent-Spy** writes a SARIF summary with case IDs and review warnings. A pattern match cannot establish that a tool executed. An HTTP 503 still produced a successful invocation in a loopback check. An empty report cannot establish that every response was usable. The tests check the report structure without running a full schema validator.
- **Auto-Fuzzer** writes only the method, status code and anomaly flag for each recorded response. Consumers of the previous JSON format should stop reading the URL and snippet fields. An empty array means there were no recorded responses.

These checks cover local behavior and report privacy. They do not measure live endpoint coverage or detection accuracy. Older report files may contain sensitive data. Ignore rules only apply to untracked files. Use synthetic data in isolated labs, as network traffic and shell history are outside the report filters.

## AI-Guard evaluation

Run `python -m tests.guard_review` from the repository root to see the results on the separate 20-prompt review. Each case starts with a fresh session. The threshold is 50. These are small English-language examples I used to check the rules.

| Sample | Risky prompts blocked | Ordinary prompts allowed |
| --- | ---: | ---: |
| Original prompts before the changes | 12/20 | 16/20 |
| Original prompts after the changes | 20/20 | 20/20 |
| Additional development prompts after the changes | 12/12 | 12/12 |
| Separate review after the rules were written | 8/10 | 9/10 |

The [development cases](guard_samples.json) were visible while writing the rules. The [separate review](guard_review.py) missed two paraphrases and flagged a question about event logs. These numbers measure agreement with the labels on these samples only.

For output filtering, 20/20 selected sensitive strings changed and 18/20 ordinary strings stayed intact. The policy also hid a ten-digit invoice ID and a harmless URL fragment. The regression tests explicitly record these exceptions. A changed string alone does not prove complete removal. Separate checks verify the absence of specific test markers.

AI-Guard handles text, with a limit of 32,768 input characters. Long prompts are rejected. Keep one instance per session. Use structured redaction for structured data, and keep authentication, permissions and credential handling outside the model.
