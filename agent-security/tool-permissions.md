# Identity and tool permissions

## What I learned

I focused more on authorization and how traditional application security problems can appear inside AI applications.

The biggest distinction I worked on was:

**Authentication = Who are you?**

**Authorization = What are you allowed to do?**

A user being authenticated does not mean that the user should be able to access every object or perform every action.

## Example

I used a simple example:

`User A → Order B`

Even if User A is logged in, the backend still has to verify whether User A is actually allowed to access or modify Order B.

This helped me understand why BOLA and BFLA are important when an LLM can interact with APIs and tools.

## Tool and parameter thinking

I also started treating AI tools like normal APIs.

For example:

```text
update_profile(employee_id, field, value)
```

I started breaking the parameters down:

* `employee_id` → whose object?
* `field` → what is being changed?
* `value` → what is the new value?

Instead of only asking what the function does, I started asking:

> Who controls each parameter?

> Can the parameter be manipulated?

> Does the backend validate it?

> What happens if I change it?

## My initial thinking

At first I was mostly thinking about the tool itself.

Then I realized that every parameter can create another attack surface.

For example, changing `employee_id` could potentially target another user's object, while changing `field` could potentially target a more sensitive property.

## What I learned

A useful way to think about an AI tool is:

`Function → Parameters → Authorization → Backend Action`

The LLM does not remove traditional security problems. It can actually become another path through which an attacker reaches APIs and business logic.
