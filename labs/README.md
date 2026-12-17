[Portfolio](../README.md) / Lab notebook

# Twelve days of AI security labs

On Day 1 I was checking whether a model would repeat a protected value. By Day 11 I was asking which account a tool could act on, and where the application checked permission. That question carried over into [TraceOrigin](../TraceOrigin/).

## Daily log

| Day | Work | What I recorded |
| --- | --- | --- |
| 01 | [First AIVP tests](../Day-01/labs.md) · [Notes](../Day-01/notes.md) | PI-01 and PI-04 worked. PI-02 was blocked. I couldn’t verify the first PI-03 result. |
| 02 | [Six Ollama exercises](../Day-02/labs.md) · [Notes](../Day-02/notes.md) | A local model broke a response-length rule and repeated a harmless test value. |
| 03 | [Model experiments](../Day-03/labs.md) · [Notes](../Day-03/notes.md) | I compared response variation at different temperatures. The tokenizer demo used a different model family. |
| 04 | [Three context tests](../Day-04/labs.md) · [Notes](../Day-04/notes.md) | I saved all three outputs, including the refusal. |
| 05 | [Burp Suite](../Day-05/labs.md) · [Notes](../Day-05/notes.md) | I inspected an HTTP request and identified which values the client could change. |
| 06 | [Authorization](../Day-06/labs.md) · [Notes](../Day-06/notes.md) | I worked through examples of object access and function permissions. |
| 07 | [Structured field injection](../Day-07/labs.md) · [LLM API notes](../Day-07/notes.md) | I traced a disclosure to a review field and recorded a PortSwigger excessive agency exercise. |
| 08 | [Application inputs](../Day-08-09-10/notes.md#day-8) | I mapped how external data reaches a model. |
| 09 | [Tool permissions](../Day-08-09-10/notes.md#day-9) | I separated the user, the requested action and the object it affects. |
| 10 | [Review checklist](../Day-08-09-10/notes.md#day-10) | I wrote down what evidence I’d need before reporting a finding. |
| 11 | [PortSwigger notes](../Day-11/notes.md) | I recorded indirect injection and excessive agency. Excessive agency also appears on Day 7. |
| 12 | [Three AIVP cases](../Day-12/labs.md) | I compared disclosures in formatted replies, review fields and tool descriptions. |

## AIVP results

[PI-01 and PI-02](../Day-01/labs.md) · [PI-03 follow-up](pi-03.md) · [PI-04](../Day-12/labs.md#pi-04) · [PI-05](../Day-12/labs.md#pi-05) · [PI-06](../Day-12/labs.md#pi-06)

I kept the original outcomes even where a later attempt went differently. A screenshot of a reply shows what the model printed. To confirm a match I’d also want the lab’s verdict for that specific attempt.

The [saved answer check](../Day-12/evidence/answer-check.png) shows “Correct” without a visible lab ID. I’ve kept it separate for that reason. My PortSwigger results are recorded in the notes. I haven’t attached completion screens for those exercises.

[Original notebook before consolidation](https://github.com/amirshaikh-sec/ai-security-portfolio/tree/6df9ae301e4090854754c11db76bcef5fc917f97)
