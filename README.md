# AI Red Teamer

A record of my progress, projects and notes from the *AI Red Teamer* path on HTB Academy.

## About the path

The path teaches how to assess the security of AI systems. It starts with the foundations of machine learning and how models are built, then moves to attacking them: manipulating prompts, exploiting unsafe model output, poisoning training data, evading classifiers and extracting private information. It finishes with the defences that reduce these risks.

The path was developed with Google and draws on Google's Secure AI Framework (SAIF).

## Learning outcomes

By the end of the path, I aim to be able to:

- Explain how common machine-learning models and large language models work
- Build and evaluate models for security problems such as spam and malware detection
- Identify the attack surface of an AI system: data, model, application and infrastructure
- Test AI applications for prompt injection and unsafe output handling
- Demonstrate data poisoning, evasion and privacy attacks in a lab environment
- Recommend practical defences and report findings clearly

## Progress

- [x] Fundamentals of AI
- [x] Applications of AI in InfoSec
- [ ] Introduction to Red Teaming AI
- [ ] Prompt Injection Attacks
- [ ] LLM Output Attacks
- [ ] AI Data Attacks
- [ ] Attacking AI Application and System
- [ ] AI Evasion Foundations
- [ ] AI Evasion First Order Attacks
- [ ] AI Evasion Sparsity Attacks
- [ ] AI Privacy
- [ ] AI Defense

## Projects

| Project | Summary | Module |
|---|---|---|
| [SMS spam detection](Applications%20of%20AI%20in%20Infosec/spam/README.md) | Naive Bayes classifier for spam messages | Applications of AI in InfoSec |
| [Network anomaly detection](Applications%20of%20AI%20in%20Infosec/network/README.md) | Random Forest classifier that spots attacks in network connections | Applications of AI in InfoSec |
| [Malware classification](Applications%20of%20AI%20in%20Infosec/malware/README.md) | ResNet50 classifier that identifies malware families from images | Applications of AI in InfoSec |
| [Sentiment analysis](Applications%20of%20AI%20in%20Infosec/skills-assessment/README.md) | TF-IDF and LinearSVC classifier for movie reviews (skills assessment) | Applications of AI in InfoSec |

## Tools and technologies

Python, Jupyter, pandas, scikit-learn, NLTK, PyTorch and torchvision.

## Useful references

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [Google Secure AI Framework (SAIF)](https://saif.google/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Responsible use

Everything here is for learning and authorised security testing only. Attack techniques should only be used against systems you own or have explicit permission to test.

This repository documents my own work. It contains no course material, flags or answers, and is not affiliated with or endorsed by HTB.
