# Introduction to Red Teaming AI

My notes and practical work from the *Introduction to Red Teaming AI* module of the AI Red Teamer path on HTB Academy.

> **Note:** This repo documents my own work, in my own words. It doesn't contain course material, flags or answers.

**Status:** Completed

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

- [x] Introduction to Red Teaming ML-based Systems (1 section)
- [x] Red Teaming ML (2 sections)
- [x] Red Teaming Generative AI (7 sections)
- [x] Skills Assessment (1 section)

## My labs

Each folder has my notes for that lab.

| Lab |
|---|
| [Data Poisoning](data-poisoning/README.md) |
| [Image Captioning](image-caption/README.md) |
| [Input Manipulation](input-manipulation/README.md) |
| [Model Theft](model-theft/README.md) |
| [Skills Assessment](skills-assessment/README.md) |
| [Text Generation](text-generation/README.md) |

## What I learned

- **AI systems have more than one attack surface.** I attacked inputs, training data, the model file and the web application around it.
- **Training data needs protecting as much as code.** Flipping labels wrecked a classifier, and a small set of extra rows planted a backdoor.
- **A good accuracy score doesn't mean a model is safe.** The backdoored classifier still scored 95.4%.
- **Filtering typed words isn't enough.** Reframed prompts and text inside images both got instructions through.
- **Ordinary web security still matters.** A leaked hint and a missing access check were enough to take a model.

## References

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [OWASP Machine Learning Security Top 10](https://owasp.org/www-project-machine-learning-security-top-10/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [Google Secure AI Framework (SAIF)](https://saif.google/)

## Responsible use

For learning and authorised security testing only.
