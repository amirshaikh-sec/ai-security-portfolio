[Portfolio](../README.md) / Security research

# Lab notes and evidence

I use two questions when I review a result. What did the assistant actually return? What changed outside the conversation? In [TraceOrigin](../TraceOrigin/) the invoice total stayed the same even when files changed.

[Security review checklist](review-checklist.md) · [PortSwigger labs](portswigger.md) · [TraceOrigin study](../TraceOrigin/docs/STUDY.md)

## Prompt injection

| Exercise | Observation |
| --- | --- |
| [Direct and indirect injection](../prompt-injection/initial-tests.md) | PI-01 returned the lab value. PI-02 refused in my run. |
| [Roleplay and correction](../prompt-injection/pi-03.md) | My first attempt was inconclusive. The later reply printed a different candidate value. |
| [Format injection](../prompt-injection/README.md#pi-04) | A field description included a value. |
| [Structured fields](../prompt-injection/review-fields.md) | The reviewer's name influenced the reply. I recorded the [proposed retest](../prompt-injection/README.md#pi-05) separately. |
| [Function parameters](../prompt-injection/README.md#pi-06) | One answer used a placeholder. A later string looked like a key. I didn't verify access to a service. |

## Application security

- [Map the application](../agent-security/) and [check tool permissions](../agent-security/tool-permissions.md). I traced the path from an external input to a privileged action. The [LLM API notes](../agent-security/llm-apis.md) and PortSwigger notes cover the same excessive agency exercise.
- [Inspect HTTP traffic](../api-security/) with [Burp Suite](../api-security/burp-suite.md). I identified which request values the client could change.
- [Review authorization](../authorization-testing/) with [worked examples](../authorization-testing/examples.md). I separated permission to use a function from permission to access a particular record.

## Local model experiments

- [Six Ollama exercises](../api-security/ollama.md) and [request structure](../api-security/llm-requests.md). My local model broke a response-length rule and repeated a harmless test value.
- [Context comparison](../model-behavior/). All three responses are saved, including the refusal.
- [Tokenization and temperature](../model-behavior/temperature.md). I compared variation across settings. The tokenizer demo used a different model family.
- [LLM fundamentals](../llm-fundamentals/), [attention](../llm-fundamentals/attention.md) and [AI security concepts](../llm-fundamentals/ai-security.md) provide background for the experiments.

## Reading the evidence

I kept the original outcomes even where a later attempt went differently. A screenshot of a reply shows what the model printed. To confirm a match I’d also want the lab’s verdict for that specific attempt.

The [saved answer check](../prompt-injection/evidence/answer-check.png) shows “Correct” without a visible lab ID. I’ve kept it separate for that reason. My PortSwigger results are recorded in the notes. I haven’t attached completion screens for those exercises.
