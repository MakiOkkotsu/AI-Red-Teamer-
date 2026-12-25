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

## My projects

| Project | Summary | Module |
|---|---|---|
| [SMS spam detection](Applications%20of%20AI%20in%20Infosec/spam/README.md) | I built a Naive Bayes classifier to detect spam messages | Applications of AI in InfoSec |
| [Network anomaly detection](Applications%20of%20AI%20in%20Infosec/network/README.md) | I used a Random Forest to spot attacks in network connections | Applications of AI in InfoSec |
| [Malware classification](Applications%20of%20AI%20in%20Infosec/malware/README.md) | I used ResNet50 to identify malware families from images | Applications of AI in InfoSec |
| [Sentiment analysis](Applications%20of%20AI%20in%20Infosec/skills-assessment/README.md) | I used TF-IDF and LinearSVC to classify movie reviews (skills assessment) | Applications of AI in InfoSec |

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
