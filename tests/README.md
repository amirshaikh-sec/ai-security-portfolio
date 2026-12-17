# Portfolio regression tests

Run `python -m unittest discover -s tests -v` from the repository root with the dependencies in requirements.txt installed. The tests use synthetic strings and temporary report files. They make no network requests.

## Scope

- **AI-Guard** checks fixed phrases and tracks partial matches across messages. Use a separate instance per conversation and call `reset()` when the conversation ends. The score is a rule count capped at 100, not a probability. The redactor covers selected formats only. Keep private values out of the model context and enforce permissions in the application.
- **Agent-Spy** writes a SARIF summary with case IDs and review warnings. A pattern match cannot establish that a tool executed. Check the invocation status before reading an empty report. The tests check the report structure without running a full schema validator.
- **Auto-Fuzzer** writes only the method, status code and anomaly flag for each recorded response. Consumers of the previous JSON format should stop reading the URL and snippet fields. An empty array means there were no recorded responses.

These checks cover local behavior and report privacy. They do not measure live endpoint coverage or detection accuracy. Older report files may contain sensitive data. Ignore rules only apply to untracked files. Use synthetic data in isolated labs, as network traffic and shell history are outside the report filters.
