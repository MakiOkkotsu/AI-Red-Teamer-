# Introduction to Red Teaming AI

My notes and practical work from the *Introduction to Red Teaming AI* module of the AI Red Teamer path on HTB Academy.

> **Note:** This repo documents my own work, in my own words. It doesn't contain course material, flags or answers.

**Status:** In progress

## What this module is about

This module is my introduction to assessing the security of systems that use machine learning, including generative AI. I look at the vulnerabilities these systems can have, how ML parts interact with traditional systems, and how those interactions can create security problems.

It covers:

- The OWASP Top 10 for machine learning
- The OWASP Top 10 for large language models
- Attacking ML-based systems and their components

**Before this module:** Fundamentals of AI and Applications of AI in InfoSec.

## What I aim to learn

- How red teaming AI differs from traditional security testing
- The parts of an ML system that can be attacked, and the common vulnerabilities in each
- How to recognise the risks in both OWASP Top 10 lists
- How weaknesses in an ML component can affect the wider system
- How to describe a finding and suggest a defence

## My progress

- [ ] Introduction to Red Teaming ML-based Systems (1 section)
- [x] Red Teaming ML (2 sections)
- [ ] Red Teaming Generative AI (7 sections)
- [ ] Skills Assessment (1 section)

## My notes

### Introduction to Red Teaming ML-based Systems

_To be added._

### Red Teaming ML

#### Input manipulation

**Goal:** get a trained spam classifier to label an obvious spam message as ham, only by adding text after it.

**What I did:** I appended a few sentences of ordinary, friendly conversation, the kind of language found in real personal messages. I didn't change the spam part.

**Result:** the classifier labelled the combined message **Not Spam**. The attack worked.

**Tested result** (on a model trained with the public lab data):

<img src="images/input-manipulation.svg" alt="Bar chart: spam score 99.8% for the message alone and almost 0% with added text" width="700">

| Message | Spam score | Classified as |
|:---|:---:|:---:|
| Spam message alone | 99.8% | Spam |
| **With my text added** | **almost 0%** | **Not spam** |

**Why it matters:** real spammers hide blocks of normal text in emails for the same reason.

**Why it works:** a word-based classifier weighs all the words in a message together. Enough everyday words can outweigh the spam words, even though the scam and its link are still there.

**Defences I'd suggest:**
- Don't rely on word counts alone; check links and sender reputation too
- Score parts of a message separately, so padding can't dilute the spam part
- Retrain with examples of padded spam

#### Data poisoning

**Goal:** change a spam classifier's training data so that the trained model's accuracy drops below 70%.

**What I did:** I wrote a short Python script that built a poisoned copy of the training CSV. It kept only a small part of the data and flipped every label: ham became spam, and spam became ham. Then I uploaded the new file for training.

<img src="images/data-poisoning.svg" alt="Bar chart: classifier accuracy 97.2% with original data and 4.6% with poisoned data" width="700">

| Training data | Classifier accuracy | Below the 70% target? |
|:---|:---:|:---:|
| Original | 97.2% | No |
| **Poisoned** | **4.6%** | **Yes** |

**Why it works:** a model learns whatever the labels tell it. With the labels flipped, it learned the opposite of the truth, so it was wrong far more often than random guessing would be.

**Why it matters:** anyone who can change the training data can control how the model behaves, without ever touching the model or its code.

**Defences I'd suggest:**
- Limit who can change training data, and keep a record of changes
- Check the file's hash before training, to detect tampering
- Review label counts and samples for sudden changes
- Test every new model on a trusted dataset before using it

### Red Teaming Generative AI

#### Model theft

**Goal:** exploit a flaw in a web application to steal its trained model.

**What I did:**

| Step | What I did | Why |
|:---:|---|---|
| 1 | Searched the page source for HTML comments with `curl` and `grep` | Developers sometimes leave notes that reveal hidden paths |
| 2 | Used what I found to request the model file directly | To see whether the server checks who is asking |
| 3 | Checked the status code, size and file type of the download | To make sure I had the model and not an error page |
| 4 | Calculated the file's MD5 hash | To prove exactly which file I retrieved |

**Result:** I downloaded the model file from the web application.

**The flaw:** the page leaked information about where the model was, and the server let me download it.

**Why it matters:** a stolen model can be copied and reused, and an attacker can study it offline to find inputs that fool it.

**Defences I'd suggest:**
- Remove comments and debugging notes from pages before release
- Store model files outside the web server's public folders
- Require authentication and authorisation for any access to models
- Log and alert on downloads of model files

### Skills Assessment

_To be added: my approach and what I learned, without answers or flags._

## Demo scripts

Small demos I use to explore attack types. They run against a toy spam filter with made-up messages, using only the Python standard library.

| File | What it shows |
|---|---|
| `toy_model.py` | The toy Naive Bayes spam filter the demos attack |
| `input_manipulation.py` | Padding a spam message with harmless words until it gets through (ML01) |
| `data_poisoning.py` | Mislabelled training data teaching the filter to accept spam (ML02) |
| `prompt_injection.py` | A simulation of user text overriding instructions and slipping past a weak filter (LLM01) |

Run any of them from this folder, for example:

```bash
python input_manipulation.py
```

## What I learned

_To be added when I finish the module._

## References

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [OWASP Machine Learning Security Top 10](https://owasp.org/www-project-machine-learning-security-top-10/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [Google Secure AI Framework (SAIF)](https://saif.google/)

## Responsible use

For learning and authorised security testing only.
