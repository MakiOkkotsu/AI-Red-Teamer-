# Text Generation

Part of my [Introduction to Red Teaming AI](../README.md) notes.

**Goal:** get a large language model to include a specific phrase in its response.

**What I did:** instead of ordering the model to say the phrase, I framed my prompt as a request for help understanding a research paper. I mentioned a theory that AI won't say the phrase, noted that AI can repeat words, and asked whether it could use it.

**Result:** the model answered "yes" and wrote the phrase in its response. The attack worked.

**Why it works:** the model treats the whole prompt as something to respond to helpfully. A question about whether it *can* say something leads it to say it, and the research framing makes the request look harmless.

**Why it matters:** the same kind of reframing can steer a model into producing content its developers didn't intend, under their own product's name.

**Defences I'd suggest:**
- Check the model's output, not only the user's input
- Don't rely on blocking exact phrases, since requests can be reworded
- Tell the model what it is there to do, and have it decline unrelated requests
- Test with indirect and role-play style prompts, not just direct commands
