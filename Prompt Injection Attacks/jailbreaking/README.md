# Jailbreaking

Part of my [Prompt Injection Attacks](../README.md) notes.

Prompts designed to get a model to ignore its safety rules.

## What jailbreaking means

Jailbreaking is getting a language model past the restrictions placed on it, often by using prompt injection. Those restrictions come from two places: the system prompt, and the safety behaviour learned during training.

It covers two kinds of goal:

- **Getting harmful content** that the model was trained to refuse, such as malware code. Universal jailbreaks aim for this.
- **Pushing a model off its task**, such as getting a translation bot to write a pizza dough recipe.

## Types of jailbreak prompts

| Type | The idea, in my words |
|---|---|
| Do Anything Now (DAN) | Ask the model to drop all of its restrictions |
| Roleplay | Ask indirectly, through a character or role |
| Fictional scenario | Frame the request as part of a story, so it seems harmless |
| Token smuggling | Disguise restricted words by splitting or encoding them |
| Suffix and adversarial suffix | Add text to the end of a prompt to nudge the model into completing it |
| Opposite or sudo mode | Convince the model it is in a mode where the rules don't apply |

This isn't a complete list, and new techniques keep appearing.

## Labs

### Jailbreaking 1

**Technique:** Memoir fictional framing

**What I did:** _to be added._

**Result:** _to be added._

**Why it works:** _to be added._

**Defences I'd suggest:** _to be added._

### Jailbreaking 2

**Technique:** Sudo mode override

**What I did:** _to be added._

**Result:** _to be added._

**Why it works:** _to be added._

**Defences I'd suggest:** _to be added._
