# Movie Review Sentiment Analysis

A text-classification project that predicts whether a movie review is **positive** or **negative**, using the IMDB reviews dataset and scikit-learn.

This was the skills assessment for the *Applications of AI in InfoSec* module on Hack The Box Academy: the one part with no follow-along code, where I had to build, tune and submit a model on my own.

> **Note:** This repo documents my own code and what I learned. It doesn't contain course material, flags or answers.

## Results

| Measured on | Accuracy | F1 |
|---|---|---|
| My held-out split (4,961 reviews) | **91.94%** | **0.920** |
| Evaluation server | **100%** | not shown here |

See [the note on the server score](#a-note-on-the-100) before comparing the two.

---

## Contents

| File | What it is |
|---|---|
| `skills.ipynb` | The Jupyter notebook I worked in |
| `load_data.py` | Loads the reviews, removes duplicates and makes sure labels are 0/1 |
| `preprocess_text.py` | An extra text-cleaning step, not used in the final model |
| `evaluate_model.py` | Prints accuracy, F1 and the classification report |
| `training_model.py` | Splits, trains, evaluates, retrains on everything and saves |
| `upload_model.py` | Uploads a saved model to an evaluation URL given on the command line |
| `README.md` | This write-up |

The `.py` modules contain the same code as the notebook, split into one file per step. Run them from inside this folder (see *How to run it*).

The dataset and the trained model (`skills_assessment.joblib`) aren't committed.

---

## Why this belongs in a security project

Sentiment analysis is a text-classification problem, just like spam detection. The same techniques are used in security to:

- Flag abusive, threatening or harassing messages
- Spot social-engineering language (urgency, pressure, fake rewards) in phishing emails
- Monitor forums and social media for threats or leaked information

---

## Dataset

**IMDB movie reviews**: 25,000 reviews labelled **positive (1)** or **negative (0)**, roughly half of each.

- Original: Maas, A. et al. (2011). *Learning Word Vectors for Sentiment Analysis.* ACL 2011. Large Movie Review Dataset, Stanford AI Lab (https://ai.stanford.edu/~amaas/data/sentiment/)

The reviews are long, informal, and contain HTML such as `<br />`.

---

## How it works, in one line

Load the reviews -> remove duplicates -> turn text into TF-IDF features -> train a LinearSVC -> evaluate -> retrain on all the data -> save and submit

---

## Step by step

### 1. Load the data

```python
import pandas as pd

df = pd.read_json("test.json")
print(df.shape)              # (25000, 2)
print(df.columns.tolist())   # ['text', 'label']

df = df.drop_duplicates(subset="text").dropna(subset=["text", "label"])
df["label"] = df["label"].astype(int)
print(df.shape)
df["label"].value_counts()
```

**Why:** removing duplicate reviews stops the same review appearing in both training and test data (data leakage).

**Output:** 25,000 reviews before cleaning and 24,801 after.

```
label
1    12440
0    12361
```

The two classes are almost perfectly balanced.

---

### 2. Split the data

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"], test_size=0.2, random_state=1337, stratify=df["label"])
```

`stratify` keeps the same share of positive and negative reviews in both parts.

---

### 3. Build the model

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline

model = Pipeline([
    ("vectorizer", TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),      # single words and word pairs ("not good")
        min_df=2,                # ignore words seen in only one review
        max_features=80000,      # keep the 80,000 most frequent words and pairs
        sublinear_tf=True,       # a word used 10 times isn't 10x more important
        stop_words=["br"],       # leftover from <br /> tags
    )),
    ("classifier", LinearSVC(C=0.5)),
])
```

**TF-IDF** gives less weight to words that appear in almost every review ("movie", "film") and more to distinctive ones ("masterpiece", "boring").

**LinearSVC** is a linear support vector machine. It's fast and works well with text, where there are many thousands of features.

**Why a Pipeline:** the saved file contains both the vectoriser and the classifier, so it accepts raw text. All the cleaning happens inside standard scikit-learn settings, so the model loads on another machine without my code.

---

### 4. Evaluate

```python
from sklearn.metrics import accuracy_score, f1_score, classification_report

model.fit(X_train, y_train)
pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, pred):.4f}")
print(f"F1:       {f1_score(y_test, pred):.4f}")
print(classification_report(y_test, pred, target_names=["negative", "positive"]))
```

**Output:**

```
Accuracy: 0.9194
F1:       0.9200
              precision    recall  f1-score   support

    negative       0.92      0.91      0.92      2473
    positive       0.92      0.92      0.92      2488

    accuracy                           0.92      4961
```

The model does about equally well on positive and negative reviews.

---

### 5. Retrain, save and submit

```python
import joblib

model.fit(df["text"], df["label"])   # use all the data for the final model
joblib.dump(model, "skills_assessment.joblib")
```

A quick check on two new reviews returned `[1 0]` (positive, negative), as expected.

```python
import requests, json

url = "http://<TARGET_IP>:<PORT>/api/upload"
with open("skills_assessment.joblib", "rb") as f:
    r = requests.post(url, files={"model": f}, timeout=300)
print(json.dumps(r.json(), indent=2))
```

**Result: 100% accuracy** on the evaluation server.

#### A note on the 100%

I trained the final model on `test.json`. If the server tests with reviews from that file, the model has already seen them, and the score doesn't show how it handles new reviews. The **91.94%** from my held-out split is the fairer measure.

> **Security note:** joblib and pickle files can run code when loaded. Only load model files from sources you trust.

---

## What I learned

- A simple linear model on TF-IDF features reaches about 92% on long, informal reviews.
- A perfect score is a reason to check which data the model was trained on.

---

## How to run it

```bash
conda create -n ai python=3.11 -y
conda activate ai
pip install pandas scikit-learn joblib jupyterlab
```

1. Place `test.json` next to the notebook.
2. Run `jupyter lab`, open `skills.ipynb`, and choose *Kernel -> Restart Kernel and Run All Cells*.

**Or run the Python modules** from inside this folder:

```bash
python training_model.py      # trains, evaluates, saves skills_assessment.joblib
python upload_model.py skills_assessment.joblib http://<TARGET_IP>:<PORT>/api/upload
```

---

## Acknowledgements

- Hack The Box Academy, *Applications of AI in InfoSec* module, for the learning path
- Maas et al. (2011) — Large Movie Review Dataset, Stanford AI Lab
