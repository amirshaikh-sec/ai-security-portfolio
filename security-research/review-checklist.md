# Security review checklist

## What I learned

I use these questions to organize my lab notes before writing up a finding.

I started connecting vulnerabilities together instead of treating every vulnerability as an isolated topic.

The main workflow I want to remember is:

`Attack Surface → Root Cause → Exploit → Impact → Defense → Retest`

## Questions I want to ask when looking at an AI application

* What can the attacker control?
* What does the LLM trust?
* What tools or functions are available?
* What parameters can be influenced?
* What sensitive data can the model reach?
* Where is authorization enforced?
* What happens if the model is manipulated?
* What is the final security impact?

## What became clearer

Prompt Injection by itself is not always the final impact.

For example:

`Prompt Injection → Tool Call → Backend → Sensitive Action`

The real severity depends on what the model can reach after it is manipulated.

This made concepts like Excessive Agency, BOLA and BFLA much easier to understand.

## Key concepts reinforced

* Prompt Injection
* Sensitive Information Disclosure
* Excessive Agency
* Authentication vs Authorization
* BOLA
* BFLA
* Least Privilege
* Trust Boundaries
* Input Validation

## What I learned

I am starting to move away from simply memorizing vulnerability names.

I want to be able to explain:

**How the attack works → why it works → what the impact is → how to fix it → how to retest it.**

That is the mindset I want to take into LLM Red Teaming.
