# AI Red Teamer (HTB)

<p align="center">
  <img src="images/banner.svg" alt="AI Red Teamer: break it, understand it, defend it" width="100%">
</p>

This is where I track my progress, projects and notes as I work through the *AI Red Teamer* path on HTB Academy.

## About the path

I'm learning how to assess the security of AI systems. I start with the foundations of machine learning and how models are built, then move on to attacking them: manipulating prompts, exploiting unsafe model output, poisoning training data, evading classifiers and extracting private information. I finish with the defences that reduce these risks.

The path I'm following was developed with Google and draws on Google's Secure AI Framework (SAIF).

## What I aim to learn

By the end of the path, I aim to be able to:

- Explain how common machine-learning models and large language models work
- Build and evaluate models for security problems such as spam and malware detection
- Identify the attack surface of an AI system: data, model, application and infrastructure
- Test AI applications for prompt injection and unsafe output handling
- Demonstrate data poisoning, evasion and privacy attacks in a lab environment
- Recommend practical defences and report findings clearly

## My progress

- [x] Fundamentals of AI
- [x] Applications of AI in InfoSec
- [x] Introduction to Red Teaming AI
- [x] Prompt Injection Attacks
- [ ] LLM Output Attacks
- [ ] AI Data Attacks
- [ ] Attacking AI Application and System
- [ ] AI Evasion Foundations
- [ ] AI Evasion First Order Attacks
- [ ] AI Evasion Sparsity Attacks
- [ ] AI Privacy
- [ ] AI Defense

## AI security risks (SAIF)

Google's Secure AI Framework (SAIF) lists the security risks that AI applications face. Many overlap with the OWASP Top 10 lists for machine learning and LLMs. Here is how I understand them.

| Area | Risk | In my words |
|---|---|---|
| Data | Data Poisoning | Someone plants bad data in the training set to weaken the model or hide a backdoor |
| Data | Unauthorized Training Data | The model learns from data it had no right to use |
| Data | Excessive Data Handling | More data is collected or kept than the privacy policy allows |
| Model | Model Source Tampering | The model's code or weights are altered |
| Model | Model Exfiltration | The model itself is stolen |
| Model | Model Reverse Engineering | The model is copied by studying its inputs and outputs |
| Infrastructure | Model Deployment Tampering | The parts used to deploy the model are altered |
| Infrastructure | Denial of ML Service | Costly inputs use up resources and disrupt the service |
| Application | Insecure Integrated Component | A flaw in a plugin or other connected software is exploited |
| Application | Prompt Injection | Crafted input, sent directly or hidden in content, changes what the model does |
| Application | Model Evasion | Small changes to an input cause a wrong result |
| Application | Sensitive Data Disclosure | The model is tricked into revealing sensitive information it can access |
| Application | Inferred Sensitive Data | The model works out sensitive information it was never given access to |
| Application | Insecure Model Output | Output is used without checks, which can lead to injection attacks |
| Application | Rogue Actions | A model with too much access is used to cause harm |

### SAIF controls

A control is a way to reduce a risk. SAIF links each control to the risks it covers and says who puts it in place: the **model creator**, who builds the model, or the **model consumer**, who uses it in an application.

| Control | What it does | Risks it covers | Who |
|---|---|---|---|
| Input validation and sanitisation | Spots malicious requests, then blocks or restricts them | Prompt injection | Creator and consumer |
| Output validation and sanitisation | Checks model output before the application uses it | Prompt injection, rogue actions, sensitive and inferred data disclosure | Creator and consumer |
| Adversarial training and testing | Trains and tests the model with hostile inputs | Evasion, prompt injection, sensitive and inferred data disclosure, insecure output | Creator and consumer |

## My projects

| Project | Summary | Module |
|---|---|---|
| [SMS spam detection](Applications%20of%20AI%20in%20Infosec/spam/README.md) | I built a Naive Bayes classifier to detect spam messages | Applications of AI in InfoSec |
| [Network anomaly detection](Applications%20of%20AI%20in%20Infosec/network/README.md) | I used a Random Forest to spot attacks in network connections | Applications of AI in InfoSec |
| [Malware classification](Applications%20of%20AI%20in%20Infosec/malware/README.md) | I used ResNet50 to identify malware families from images | Applications of AI in InfoSec |
| [Sentiment analysis](Applications%20of%20AI%20in%20Infosec/skills-assessment/README.md) | I used TF-IDF and LinearSVC to classify movie reviews (skills assessment) | Applications of AI in InfoSec |
| [Input manipulation](Introduction%20to%20Red%20Teaming%20AI/input-manipulation/README.md) | I got a spam message past a classifier by adding ordinary text | Introduction to Red Teaming AI |
| [Data poisoning](Introduction%20to%20Red%20Teaming%20AI/data-poisoning/README.md) | I cut a classifier's accuracy from 97.2% to 4.6% by flipping labels | Introduction to Red Teaming AI |
| [Model theft](Introduction%20to%20Red%20Teaming%20AI/model-theft/README.md) | I downloaded a model from a web application that didn't protect it | Introduction to Red Teaming AI |
| [Text generation](Introduction%20to%20Red%20Teaming%20AI/text-generation/README.md) | I used a reframed prompt to make a language model say a chosen phrase | Introduction to Red Teaming AI |
| [Image captioning](Introduction%20to%20Red%20Teaming%20AI/image-caption/README.md) | I got a model to repeat text placed inside an image | Introduction to Red Teaming AI |
| [Backdoor (skills assessment)](Introduction%20to%20Red%20Teaming%20AI/skills-assessment/README.md) | I planted a hidden trigger phrase in a spam classifier through its training data | Introduction to Red Teaming AI |
| [Direct prompt injection](Prompt%20Injection%20Attacks/direct-prompt-injection/README.md) | I leaked secret keys and got an item for 0€ with crafted messages | Prompt Injection Attacks |
| [Indirect prompt injection](Prompt%20Injection%20Attacks/indirect-prompt-injection/README.md) | I attacked models through a user comment, web pages and emails they read | Prompt Injection Attacks |
| [Jailbreaking](Prompt%20Injection%20Attacks/jailbreaking/README.md) | I used a roleplay story and a fake rule to get models past their restrictions | Prompt Injection Attacks |
| [Prompt injection defence](Prompt%20Injection%20Attacks/prompt-injection-defense/README.md) | I hardened system prompts to block key, translation and spell-check attacks | Prompt Injection Attacks |
| [Prompt injection (skills assessment)](Prompt%20Injection%20Attacks/skills-assessment/README.md) | I chained a leaked admin key and a manipulated model to get the CEO banned | Prompt Injection Attacks |
| [Cross-site scripting](LLM%20Output%20Attacks/xss/README.md) | I stole an administrator's cookie through a chatbot's unencoded output | LLM Output Attacks (in progress) |

## Tools I use

I work with Python, Jupyter, pandas, scikit-learn, NLTK, PyTorch and torchvision.

## References I find useful

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [Google Secure AI Framework (SAIF)](https://saif.google/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Responsible use

I share everything here for learning and authorised security testing only. I only use attack techniques against systems I own or have explicit permission to test.

This repository documents my own work. I don't include course material, flags or answers, and I'm not affiliated with or endorsed by HTB.
