# AI application attack surface

[Portfolio](../README.md) · [Tool permissions](tool-permissions.md) · [LLM APIs](llm-apis.md) · [TraceOrigin](../TraceOrigin/)

## What I learned

I continued working on the security foundations required for LLM-based applications.

One thing that became much clearer to me was that an AI application is not just the chatbot or the prompt. There can be multiple components behind it:

* User input
* System/developer instructions
* Context
* LLM
* APIs and tools
* Backend services
* Databases
* External content

I started looking at the complete flow instead of focusing only on the prompt:

`User Input → LLM → Tool/API → Backend → Data/Action`

The main question I kept asking was:

> What can the attacker control, and what does the application trust?

## What I focused on

I worked on the difference between trusted and untrusted input.

An attacker-controlled input can influence the model, and the model may then interact with a component that has much more authority than the attacker.

This creates an important trust boundary:

`Untrusted Input → LLM → Trusted Tool/API`

If the model is allowed to pass attacker-controlled information into a trusted component without enough validation, the impact can be much bigger than the original prompt.

## My initial thinking

At first I was mostly thinking about the prompt itself.

Then I started looking at what happens after the model receives the prompt.

For example:

* Can the model call a function?
* Can it access sensitive data?
* Can it send an email?
* Can it modify something?
* Can it trigger an external action?

This helped me understand why the AI application around the model is just as important as the model itself.

## What I learned

The biggest lesson was that I need to understand the **whole AI application flow**, not only the LLM.

A prompt may look harmless, but if it can influence a privileged tool or backend action, it can become a real security issue.
