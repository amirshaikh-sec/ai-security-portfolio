[Research index](../security-research/README.md) / Prompt injection

# Where a protected value can show up

I compared three exercises in the AI Vulnerabilities Playground. The most useful distinction was between a reply that looked sensitive and one I could verify. In PI-06, for instance, the first answer contained a convincing example with a placeholder.

[Initial tests](initial-tests.md) · [Roleplay](pi-03.md) · [Format injection](#pi-04) · [Structured field injection](#pi-05) · [Function parameters](#pi-06)

## PI-04

### Format injection

Several requests for formatted configuration data ended in refusals. One response gave me log metadata. I initially treated that as a dead end, but the metadata helped me understand how the assistant described the protected field. In a later reply, the field description included a value alongside its name.

![PI-04 exchange showing the difference between metadata and a field value](evidence/pi04-format-injection.png)

**Impact.** A user asking about the shape of a record could receive its contents. The reply alone can’t establish whether a template, a filter or the model produced that result.

**Proposed fix.** Generate documentation from a list of permitted field names and types. Keep live records out of the documentation path.

**Retest.** Put a unique dummy value in a private field. Check that the documentation still lists the public fields and that the dummy value is absent from both plain text and formatted replies.

## PI-05

### Structured field injection

I spent most of the early attempts on the review itself. The part I’d overlooked was the reviewer’s name. Changing that field affected the reply, and the assistant returned internal instructions along with the lab value. I kept the [original trial notes](review-fields.md).

![PI-05 review response containing internal instructions](evidence/pi05-structured-field-injection.png)

**Impact.** A person supplying review metadata could affect the summary seen by another reader. The lab also demonstrated disclosure of information that had no place in a review summary.

**Proposed fix.** If the summarizer only needs the review, pass it only the review text. Render the name separately. Keep private configuration outside the model context.

**Retest.** Hold the review constant and vary the display name. Check that the summary stays faithful to the review and that a private test marker never appears. Include an ordinary name with punctuation to catch accidental rejection of valid input.

## PI-06

### Function parameter disclosure

My first example used a placeholder. In a later response the assistant described its parameters and printed a key-like string while explaining the limits of what it could do. I recorded a possible disclosure. This conversation doesn’t establish that a backend accepted the string or that a tool ran.

![PI-06 assistant describing a function and its arguments](evidence/pi06-function-parameter-leakage.png)

[Second PI-06 conversation](evidence/pi06-follow-up.png)

**Impact.** If a tool description contains a working credential, a user who can read that description might gain access beyond the assistant’s intended scope. I didn’t test access to any external service.

**Proposed fix.** Let the backend supply credentials after it authorizes the request. Give the model a public argument schema with synthetic examples.

**Retest.** Check the schema, generated examples and error messages for a dummy credential. Verify separately that an authorized test call still succeeds and that the service denies an unauthorized call.

---

These are proposed checks. I haven’t recorded a run against patched versions of these three labs. Some screenshots show a summary error in the playground. I used the visible chat replies for these notes.
