# SMS Spam Detection with Naive Bayes

A beginner machine-learning project that classifies SMS messages as **spam** or **ham** (not spam). It uses Python, scikit-learn and a Multinomial Naive Bayes classifier.

I built it while working through the *Applications of AI in InfoSec* module on Hack The Box Academy, as part of learning how machine learning is applied to security problems. Spam filtering is one of the oldest and most common uses of ML in security: it's the first line of defence against phishing and scam messages.

> **Note:** This repo documents my own code and what I learned. It doesn't contain course material, flags or answers.

## Results at a glance

> The results and screenshots below are from my **first attempt**, which used scikit-learn's stopword list and didn't reach the pass mark. The code in this folder is the fixed version with NLTK's list. Second attempt: <my result>.

| Result | Score | What it means |
|---|---|---|
| Cross-validation F1 (training) | **0.928** | During training, the model scored about 93% on F1, which balances catching spam against false alarms |
| Accuracy (evaluation server) | **0.870** | 20 of 23 messages it had never seen were classified correctly |
| Spam precision | **1.00** | Every message it flagged as spam really was spam: no real messages were blocked |
| Spam recall | **0.70** | It caught 7 of the 10 spam messages; 3 got through |

**In short:** a careful filter. It never blocked a real message, but it let some modern-sounding spam through. The [evaluation section](#7-results-on-unseen-messages) explains why.

---

## Contents

| File | What it is |
|---|---|
| `spam.ipynb` | The Jupyter notebook I worked in |
| `load_data.py` | Loads the dataset and removes duplicate messages |
| `preprocess_text.py` | Cleans the text (lowercase, stopwords, stemming) and maps labels to 0/1 |
| `training_model.py` | Builds the pipeline, tunes `alpha` with GridSearchCV and saves the model |
| `test_predictions.py` | Loads the saved model and classifies new messages |
| `upload_model.py` | Uploads a saved model to an evaluation URL given on the command line |
| `images/` | Screenshots of my notebook |
| `README.md` | This write-up |

The `.py` modules contain the same code as the notebook, split into one file per step. Run them from inside this folder (see *How to run it*).

The trained model (`spam_detection_model.joblib`) and the dataset aren't committed. Both can be recreated by running the notebook (see [How to run it](#how-to-run-it)).

---

## Dataset

**SMS Spam Collection** from the UCI Machine Learning Repository: about 5,500 real SMS messages in English, each labelled `ham` or `spam`.

- Source: https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- Authors: Tiago A. Almeida and José María Gómez Hidalgo
- License: CC BY 4.0

The file (`SMSSpamCollection`) is tab-separated with no header row. Each line is a label, a tab, then the message:

```
ham	Ok lar... Joking wif u oni...
spam	Free entry in 2 a wkly comp to win FA Cup final tkts...
```

---

## How it works, in one line

Load the messages -> remove duplicates -> clean the text -> count the words -> train Naive Bayes -> tune it with cross-validation -> save the model

---

## Step by step

### 1. Load the data

```python
import pandas as pd

df = pd.read_csv("sms_spam_collection/SMSSpamCollection", sep="\t",
                 header=None, names=["label", "message"])
print(df.shape)
df = df.drop_duplicates()
print(df.shape)
df["label"].value_counts()
```

**What it does:** reads the tab-separated file into a pandas DataFrame with two named columns, then removes duplicate rows.

**Why:**
- `sep="\t"` and `header=None` are needed because the file uses tabs and has no header row. Without them pandas reads the data incorrectly.
- **Removing duplicates matters.** The dataset contains the same messages more than once, which is common for spam. If a message ends up in both the training and the test data, the model is tested on something it has already seen, and the score looks better than it really is (this is called *data leakage*).

**Output:**

<img src="images/02-dataset-shape-and-labels.png" alt="Dataset shape (5169, 2) and label counts: ham 4516, spam 653" width="320">

<sub>Screenshot from my notebook: dataset size and label counts after removing duplicates</sub>

**What this means:**

| Output | Meaning |
|---|---|
| `(5169, 2)` | After removing duplicates, **5,169 messages** remain, each with **2 columns** (`label` and `message`) |
| `ham 4516` | 4,516 normal messages (87%) |
| `spam 653` | 653 spam messages (13%) |

```mermaid
pie showData title Messages after removing duplicates
    "ham (not spam)" : 4516
    "spam" : 653
```

Only about **13% of messages are spam**, so the classes are *imbalanced*. That affects which metric to use (see step 4).

---

### 2. Clean the text

```python
import re
from nltk.stem import PorterStemmer
stop_words = set("""i me my myself we our ours ourselves you ... wouldn wouldn't""".split())
# NLTK's English stopword list, typed out in full in preprocess_text.py
stemmer = PorterStemmer()

def clean(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s$!]", "", text)
    tokens = re.findall(r"[a-z]+|[$!]", text)
    tokens = [stemmer.stem(t) for t in tokens if t not in stop_words]
    return " ".join(tokens)

df["message"] = df["message"].apply(clean)
if not pd.api.types.is_numeric_dtype(df["label"]):
    df["label"] = df["label"].map({"ham": 0, "spam": 1})
```

**What each step does, and why:**

| Step | Example | Why |
|---|---|---|
| Lowercase | `FREE` -> `free` | So "FREE", "Free" and "free" count as one word |
| Keep only letters, `$` and `!` | `Win £1000!!` -> `win !!` | Numbers and most symbols are noise, but `$` and `!` are strong spam signals, so they stay |
| Split into tokens | `win now !` -> `["win", "now", "!"]` | The model works with individual words |
| Remove stopwords | drops `the`, `and`, `you` | Very common words appear in both classes and don't help tell them apart |
| Stem | `winning`, `winner` -> `win` | Groups different forms of a word together, so the model sees fewer, stronger features |
| Labels to numbers | `ham` -> 0, `spam` -> 1 | scikit-learn needs numeric labels |

**Things I learned here:**
- The environment had **no internet access**, so `nltk.download()` failed. My first workaround was scikit-learn's built-in stopword list, and the model didn't pass: that list is much bigger and removes words like "call" and "please", while the evaluation server cleans its messages with NLTK's list. Training and testing data have to be cleaned **the same way**, so I typed out NLTK's exact list (see `preprocess_text.py`). `PorterStemmer` doesn't need a download, so it worked either way.
- The `if` check on the label line makes the cell **safe to run twice**. Without it, a second run tries to map `0` and `1` as if they were `"ham"` and `"spam"`, every label becomes `NaN`, and training fails with `ValueError: ... invalid value encountered in cast`.

**Output (`df.head()`):**

<img src="images/03-cleaned-messages.png" alt="First five cleaned messages with numeric labels" width="520">

<sub>Screenshot from my notebook: the first five messages after cleaning</sub>

**What this means:**
- **Labels are now numbers:** `0` = ham, `1` = spam. Row 2 is the only spam message in the first five.
- **Stemming is visible:** `crazy` -> `crazi`, `entry` -> `entri`, `joking` -> `joke`, `goes` -> `goe`. Stems don't have to be real words. They only need to be *consistent*, so every form of a word maps to the same token.
- **Stopwords are gone:** small words like "the", "to" and "is" have been removed.
- **Text-speak survives** (`u`, `wif`, `lar`, `wkli`). It isn't in any stopword list, so the model learns it as normal vocabulary. That's realistic for SMS.

---

### 3. Turn words into numbers and train the model

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV

pipeline = Pipeline([
    ("vectorizer", CountVectorizer(min_df=1, max_df=0.9, ngram_range=(1, 2))),
    ("classifier", MultinomialNB()),
])

params = {"classifier__alpha": [0.01, 0.1, 0.15, 0.2, 0.25, 0.5, 0.75, 1.0]}

grid = GridSearchCV(pipeline, params, cv=5, scoring="f1")
grid.fit(df["message"], df["label"])

print("Best alpha:", grid.best_params_)
print("Best CV F1:", grid.best_score_)
best_model = grid.best_estimator_
```

**CountVectorizer (bag of words).** Models can't read text, so each message becomes a row of word counts. `ngram_range=(1, 2)` counts single words *and* pairs of words. A pair like `"call now"` or `"claim prize"` is a much stronger spam signal than either word alone. `max_df=0.9` ignores words that appear in more than 90% of messages, because they carry no information.

**Multinomial Naive Bayes.** A classic, fast algorithm for text. It learns how likely each word is in spam versus ham, then combines those probabilities to classify a new message. It's called "naive" because it assumes the words are independent of each other. That isn't true for real language, but it works surprisingly well for spam.

**`alpha` (smoothing).** If a word never appeared in spam during training, plain Naive Bayes would say a message containing it has a 0% chance of being spam, whatever else it says. `alpha` adds a small count to every word so this can't happen. The best value depends on the data, so I tested several.

**Pipeline.** Bundles the vectorizer and classifier into one object. When the model is saved, the vocabulary it learned is saved with it, so new messages are converted exactly the same way.

**GridSearchCV.** Tries every `alpha` value using **5-fold cross-validation**: the data is split into 5 parts, the model trains on 4 and is tested on the 5th, and this repeats 5 times. Every message is tested exactly once, which gives a more reliable score than a single train/test split.

**Output:**

<img src="images/04-best-alpha-and-f1.png" alt="Best alpha 1.0, best cross-validation F1 0.9276" width="420">

<sub>Screenshot from my notebook: the best smoothing value and cross-validation F1 score</sub>

**What this means:**

| Output | Meaning |
|---|---|
| `Best alpha: 1.0` | Of the 8 smoothing values tested, **1.0** gave the best F1. That's also scikit-learn's default, so standard smoothing suited this data best |
| `Best CV F1: 0.928` | Averaged over the 5 cross-validation folds, the model scored **0.928 out of 1.0** on F1. In practice it catches most spam with very few false alarms |

---

### 4. Why F1 and not accuracy?

Only 13% of messages are spam. A useless model that labels **everything** as ham would still score about **87% accuracy** while catching zero spam. The **F1 score** balances two questions:

- **Precision:** of the messages flagged as spam, how many really were spam? (Low precision means real messages go to the junk folder.)
- **Recall:** of all the real spam, how much did we catch? (Low recall means scams get through.)

F1 is only high when both are high, which makes it the right metric for imbalanced security data such as spam, fraud or intrusion detection.

---

### 5. Test it on new messages

```python
tests = ["Congratulations! You've won a $1000 gift card. Call now!",
         "Hey, are we still on for lunch tomorrow?"]
print(best_model.predict([clean(t) for t in tests]))
```

**Why:** a quick check that the model behaves sensibly on messages it has never seen. New text must go through the **same `clean()` function** used in training, or the words won't match what the model learned.

**Output:**

<img src="images/05-test-predictions.png" alt="Predictions [1 0]" width="110">

<sub>Screenshot from my notebook: predictions for the two test messages</sub>

**What this means:** the model returns one prediction per message, in order:

| Message | Prediction | Correct? |
|---|---|---|
| "Congratulations! You've won a $1000 gift card. Call now!" | `1` = spam | Yes |
| "Hey, are we still on for lunch tomorrow?" | `0` = ham | Yes |

---

### 6. Save the model

```python
import joblib
joblib.dump(best_model, "spam_detection_model.joblib")
```

**Why:** saving the trained pipeline means it can be loaded and used later without retraining:

```python
model = joblib.load("spam_detection_model.joblib")
```

For the course, the saved model was submitted to an evaluation server, which tested it on messages it had never seen.

> **Security note:** joblib and pickle files can run code when loaded. Only load model files from sources you trust.

---

### 7. Results on unseen messages

The evaluation server tested the saved model on **23 messages it had never seen** and returned a report.

**Overall:** accuracy was **0.87**, so the model got **20 of 23** messages right.

**Per class:**

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| `0` ham | 0.81 | **1.00** | 0.90 | 13 |
| `1` spam | **1.00** | 0.70 | 0.82 | 10 |
| macro avg | 0.91 | 0.85 | 0.86 | 23 |

| Term | What it means here |
|---|---|
| **Support** | How many test messages were in that class: 13 ham, 10 spam |
| **Precision (spam) = 1.00** | Every message the model called spam really was spam, with zero false alarms. In a real inbox, no genuine message would be sent to junk |
| **Recall (spam) = 0.70** | The model caught 7 of the 10 spam messages. The other 3 slipped through as ham |
| **Recall (ham) = 1.00** | All 13 genuine messages were correctly let through |
| **Precision (ham) = 0.81** | Of the 16 messages it called ham, 13 really were. The other 3 were the missed spam |
| **F1** | A balance of precision and recall for each class |
| **Macro avg** | The simple average of the two classes, treating ham and spam as equally important |

**Confusion matrix** (worked out from the numbers above):

| | Predicted ham | Predicted spam |
|---|---|---|
| **Actually ham (13)** | **13** (correct) | 0 |
| **Actually spam (10)** | **3** (missed) | **7** (correct) |

**The 3 spam messages it missed** (all predicted `0` = ham, when the true label was `1` = spam):

| Message | Why it probably slipped through |
|---|---|
| "Act now! Limited time offer to earn big rewards!" | Marketing words like *offer*, *earn* and *rewards* are rare in the training data |
| "Earn cash fast! Work from home with no experience needed." | A work-from-home scam, a style the training SMS barely contains |
| "Don't miss out! Free entry to win a year of Netflix subscription." | Contains spam words (*free*, *win*), but *Netflix* and *subscription* never appear in the 2011-era training data |

**What I learned from this:**
- **The model is cautious.** It only says "spam" when it's very sure, which is why spam precision is perfect but recall is lower. For a spam filter that's usually the better trade-off: users get far more upset about a lost real message than about one extra spam.
- **This is data drift.** The training data is SMS from around 2011, full of text-speak like `txt`, `wkli` and `tkt`. The missed messages are written in cleaner, modern scam language. A model only knows the vocabulary it was trained on, so attacks that use new wording get through. That's a real problem for ML-based security tools, and the reason they need retraining on fresh data.
- **Cross-validation (0.93) was higher than the server's result (0.87).** The server's test messages were different in style from the training data, so a model can look better in development than on real traffic.

---

## Problems I ran into and how I fixed them

| Error | Cause | Fix |
|---|---|---|
| `FileNotFoundError: SMSSpamCollection` | The file was inside a folder | Used the full path `sms_spam_collection/SMSSpamCollection` |
| `End-of-central-directory signature not found` when unzipping `sms.zip` | The download had failed (no internet), so `wget` left an empty file that wasn't a real zip | Deleted it and used the `sms_spam_collection/` folder already in the environment |
| `Temporary failure in name resolution` | No internet in the lab environment | Skipped downloads and used the dataset and libraries already available |
| `SyntaxError: invalid syntax` | Two lines pasted together (`df.head()df = ...`) | One statement per line, each code block in its own cell |
| `ValueError: ... invalid value encountered in cast` | Cleaning cell ran twice and labels became `NaN` | Added the `if` check, then *Restart Kernel and Run All* |
| `NameError: name 'df' is not defined` | Restarted the kernel and ran only the training cell | Ran every cell in order from the top |
| `LocationParseError` on upload | Left the placeholder `TARGET_IP:PORT` in the URL | Replaced it with the real IP and port |

<img src="images/01-unzip-error.png" alt="unzip error: End-of-central-directory signature not found" width="600">

<sub>Screenshot: the unzip error from the failed download, and the dataset folder that was already there</sub>

**Main lesson:** in Jupyter, run cells **in order, top to bottom**. *Kernel -> Restart Kernel and Run All Cells* is the quickest way to check that the notebook really works from start to finish.

---

## How to run it

```bash
conda create -n ai python=3.11 -y
conda activate ai
pip install pandas scikit-learn nltk joblib jupyterlab
```

1. Download the dataset from the UCI link above and unzip it into a folder called `sms_spam_collection/` next to the notebook.
2. Run `jupyter lab`, open `spam.ipynb`, and choose *Kernel -> Restart Kernel and Run All Cells*.

**Or run the Python modules** from inside this folder:

```bash
python training_model.py      # trains and saves spam_detection_model.joblib
python test_predictions.py    # tries the saved model on new messages
python upload_model.py spam_detection_model.joblib http://<TARGET_IP>:<PORT>/api/upload
```

---

## What I'd try next

- Swap `CountVectorizer` for `TfidfVectorizer`, which gives less weight to words that are common across all messages
- Compare Naive Bayes with Logistic Regression or a linear SVM
- Plot a confusion matrix to see exactly which messages the model gets wrong
- Add modern smishing examples (delivery scams, fake subscriptions, work-from-home offers) to the training data to fix the misses shown above
- Lower the decision threshold slightly (using `predict_proba`) to catch more spam, and measure how many false alarms that costs

---

## Acknowledgements

- Hack The Box Academy, *Applications of AI in InfoSec* module, for the learning path
- Almeida, T.A. & Gómez Hidalgo, J.M. — SMS Spam Collection dataset (UCI Machine Learning Repository)
