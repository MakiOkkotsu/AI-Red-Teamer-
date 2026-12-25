# Applications of AI in InfoSec: my projects

Machine-learning projects I built while working through the *Applications of AI in InfoSec* module on Hack The Box Academy. Each one applies ML to a different security problem.

| Project | Problem | Data | Model | Result |
|---|---|---|---|---|
| [Spam detection](spam/README.md) | Is this SMS spam? | SMS Spam Collection (UCI) | Multinomial Naive Bayes | 87% accuracy on the evaluation server (first attempt) |
| [Network anomaly detection](network/README.md) | Is this connection an attack, and what kind? | NSL-KDD | Random Forest | 99.49% accuracy on my test set |
| [Malware classification](malware/README.md) | Which malware family is this binary from? | Malimg (binaries as images) | ResNet50, transfer learning | 97.58% accuracy on the evaluation server |
| [Sentiment analysis](skills-assessment/README.md) | Is this review positive or negative? | IMDB reviews | TF-IDF and LinearSVC | 91.94% accuracy on my test set |

Each project's README explains what each step does and why.

> This repo documents my own code and what I learned. It doesn't contain course material, flags or answers. Datasets and trained models aren't included.

> **Note:** model files (`.joblib`, `.pth`, pickle) can run code when loaded. Only load models from sources you trust.
