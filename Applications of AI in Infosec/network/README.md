# Network Anomaly Detection with a Random Forest

A machine-learning project that classifies network connections as **normal traffic** or one of four **attack types**, using the NSL-KDD dataset and a Random Forest classifier in scikit-learn.

I built it while working through the *Applications of AI in InfoSec* module on HTB Academy. This is the core idea behind an ML-based **intrusion detection system (IDS)**: learn what normal traffic looks like, and flag connections that look like known attacks.

> **Note:** This repo documents my own code and what I learned. It doesn't contain course material, flags or answers.

---

## Contents

| File | What it is |
|---|---|
| `load_data.py` | Loads `KDD+.txt` with its 43 column names |
| `attack_labels.py` | Groups attack names into 5 classes |
| `feature_engineering.py` | One-hot encodes text columns and selects numeric features |
| `split_dataset.py` | Splits into training, validation and test sets (seed 1337) |
| `evaluate_model.py` | Prints accuracy, weighted F1 and the per-class report |
| `training_model.py` | Runs everything: load, label, features, split, train, evaluate, save |
| `upload_model.py` | Uploads a saved model to an evaluation URL given on the command line |
| `images/` | Confusion matrix of the test results |
| `README.md` | This write-up |

The `.py` modules contain the same code as the notebook, split into one file per step. Run them from inside this folder (see *How to run it*).

The dataset and the trained model (`network_anomaly_detection_model.joblib`, over 100 MB) aren't committed. Run `training_model.py` to recreate the model.

---

## Dataset

**NSL-KDD**, an improved version of the classic KDD Cup 1999 intrusion-detection dataset. The original had a huge number of duplicate records; NSL-KDD removes them.

- Source: Canadian Institute for Cybersecurity, University of New Brunswick (https://www.unb.ca/cic/datasets/nsl.html)
- Copy I used: [KDD_dataset.zip](https://cdn.services-k8s.prod.aws.htb.systems/content/modules/292/KDD_dataset.zip) from the course. Its `KDD+.txt` has 148,517 connections
- Paper: Tavallaee, M., Bagheri, E., Lu, W. & Ghorbani, A. (2009). *A Detailed Analysis of the KDD CUP 99 Data Set.*

Each row is one network **connection**, described by **41 features**, plus the attack name and a difficulty level. The features fall into three groups:

| Group | Examples | What it tells you |
|---|---|---|
| Basic | `duration`, `protocol_type`, `service`, `src_bytes`, `dst_bytes`, `flag` | What the connection was and how much data moved |
| Content | `num_failed_logins`, `root_shell`, `num_file_creations` | Suspicious activity inside the session |
| Traffic | `count`, `srv_count`, `serror_rate`, `same_srv_rate` | How this connection compares with recent connections to the same host or service |

The file (`KDD+.txt`) has **no header row**, so the column names are added when loading.

---

## How it works, in one line

Load the connections -> name the columns -> group attacks into 5 classes -> one-hot encode the text columns -> split into train / validation / test -> train a Random Forest -> evaluate -> save the model

---

## Step by step

### 1. Load the data

```python
import pandas as pd
import numpy as np

columns = [
    'duration', 'protocol_type', 'service', 'flag', 'src_bytes', 'dst_bytes',
    # ... all 41 feature names ...
    'attack', 'level'
]
df = pd.read_csv("KDD+.txt", names=columns)
df.shape
```

**Why:** without `names=`, pandas would treat the first connection as the header row and lose it. The column names have to be exactly right, because later steps select columns by name.

**Output:** `(148517, 43)` (41 features + `attack` + `level`)

---

### 2. Group the attacks into classes

The dataset contains dozens of specific attack names (`neptune`, `smurf`, `portsweep`, `guess_passwd` and so on). I grouped them into the **four standard categories** plus normal:

| Class | Label | What the attacker is doing | Examples |
|---|---|---|---|
| Normal | 0 | Not an attack | `normal` |
| DoS | 1 | Flooding a service so legitimate users can't reach it | `neptune`, `smurf`, `teardrop` |
| Probe | 2 | Scanning to find hosts, ports and weaknesses | `portsweep`, `nmap`, `satan` |
| Privilege escalation (U2R) | 3 | A local user trying to gain root | `buffer_overflow`, `rootkit` |
| Access (R2L) | 4 | A remote attacker trying to get a local account | `guess_passwd`, `ftp_write` |

```python
df['attack_flag'] = df['attack'].apply(lambda a: 0 if a == 'normal' else 1)

def map_attack(a):
    if a in dos_attacks: return 1
    if a in probe_attacks: return 2
    if a in privilege_attacks: return 3
    if a in access_attacks: return 4
    return 0

df['attack_map'] = df['attack'].apply(map_attack)
df['attack_map'].value_counts()
```

**Why:** dozens of classes, many with only a handful of examples, are very hard to learn. Grouping by *what the attacker is trying to achieve* gives classes that are more useful to a security analyst and easier for the model.

**Lesson learned:** the attack-name lists must match the names in the dataset **character for character**, misspellings included. If a name is "corrected", those rows silently fall through to `return 0` and get labelled as normal traffic.

**Output (`value_counts()`):**

| Class | Connections |
|---|---:|
| Normal | 77,207 |
| DoS | 53,387 |
| Probe | 14,077 |
| Access | 3,738 |
| Privilege escalation | 108 |

**What I found when checking this:** three attack names in the data aren't matched by my lists: `httptunnel` (133 rows), `loadmodule` (11) and `xlock` (9). My lists spell them `http_tunnel`, `loadmdoule` and `xclock`, so these 153 attack connections were labelled **Normal**. The scores below come from this labelling. Next time I'd print every name that falls through to Normal and check it.

The classes are **very imbalanced**: Normal and DoS make up most of the data, and privilege escalation has very few examples. This affects the metric choice in step 6.

---

### 3. Turn text columns into numbers (one-hot encoding)

```python
encoded = pd.get_dummies(df[['protocol_type', 'service']])

numeric_features = ['duration', 'src_bytes', 'dst_bytes', ...]

train_set = encoded.join(df[numeric_features])
multi_y = df['attack_map']
```

**Why:** `protocol_type` (`tcp`, `udp`, `icmp`) and `service` (`http`, `ftp`, `smtp`…) are text, and models need numbers. **One-hot encoding** creates one 0/1 column per value, such as `protocol_type_tcp` and `service_http`.

The obvious shortcut, numbering them `tcp=1, udp=2, icmp=3`, would be wrong. The model would assume `icmp` is "bigger" than `tcp`, which means nothing.

---

### 4. Split into training, validation and test sets

```python
from sklearn.model_selection import train_test_split

train_X, test_X, train_y, test_y = train_test_split(
    train_set, multi_y, test_size=0.2, random_state=1337)

multi_train_X, multi_val_X, multi_train_y, multi_val_y = train_test_split(
    train_X, train_y, test_size=0.3, random_state=1337)
```

| Set | Share | Used for |
|---|---|---|
| Training | 56% | The model learns from this |
| Validation | 24% | Checking and tuning while building |
| Test | 20% | One final, honest score on data the model never saw |

**Why:** a model must be scored on data it hasn't learned from, or the score just measures memorisation. `random_state=1337` fixes the random shuffle, so the split (and the results) are the same every time.

---

### 5. Train a Random Forest

```python
from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier(random_state=1337)
rf.fit(multi_train_X, multi_train_y)
```

**What it is:** a collection of decision trees. Each tree learns simple yes/no rules ("is `src_bytes` above X? is `serror_rate` above Y?") from a random sample of the data, and the forest takes a vote.

**Why it suits this problem:**
- It copes well with a mix of feature types and scales (bytes in the millions next to rates between 0 and 1), so no scaling is needed
- Combining many trees reduces overfitting compared with a single tree
- It can show which features mattered most (`rf.feature_importances_`), which helps explain *why* traffic was flagged. That matters in security work.

---

### 6. Evaluate

```python
from sklearn.metrics import accuracy_score, f1_score, classification_report

val_pred = rf.predict(multi_val_X)
print("Val accuracy:", accuracy_score(multi_val_y, val_pred))
print("Val F1 (weighted):", f1_score(multi_val_y, val_pred, average='weighted'))

test_pred = rf.predict(test_X)
print(classification_report(test_y, test_pred))
```

**Why weighted F1:** `f1_score` defaults to two classes and errors on five. `average='weighted'` calculates F1 for each class and averages them, weighted by class size.

**Why the classification report matters most:** with this much imbalance, the overall score is dominated by Normal and DoS. The per-class rows show how the model does on the **rare but dangerous** classes (privilege escalation and remote access), which is what a real IDS most needs to catch.

**Test set results** (29,704 connections the model didn't train on):

<img src="images/confusion-matrix.png" alt="Confusion matrix of actual and predicted classes on the test set" width="600">

The diagonal shows correct predictions. Everything off the diagonal is a mistake.

| Class | Precision | Recall | F1 | Connections |
|---|---|---|---|---|
| Normal | 0.99 | 1.00 | 1.00 | 15,402 |
| DoS | 1.00 | 1.00 | 1.00 | 10,721 |
| Probe | 0.99 | 1.00 | 1.00 | 2,796 |
| Privilege | 0.62 | 0.24 | 0.34 | 21 |
| Access | 0.96 | 0.92 | 0.94 | 764 |

**Accuracy: 99.49%** (29,553 of 29,704 correct). **Weighted F1: 0.995.**

**What this means:**
- DoS and Probe attacks are detected almost perfectly.
- **Privilege escalation is the weak spot:** only 5 of 21 were caught, and 14 were labelled as normal traffic. There are very few examples to learn from.
- 59 remote access attacks were labelled as normal. In a real IDS, these missed attacks matter more than the overall score.

---

### 7. Save the model

```python
import joblib
joblib.dump(rf, "network_anomaly_detection_model.joblib")
```

For the course, the saved model was submitted to an evaluation server that applied the same preprocessing to its own unseen data. That's why every preprocessing step (column names, attack mapping, one-hot encoding) had to match exactly.

> **Security note:** joblib and pickle files can run code when loaded. Only load model files from sources you trust.

---

## Problems I ran into and how I fixed them

| Error | Cause | Fix |
|---|---|---|
| `KeyError` on a column | A column name typed differently | Copied the full column list again |
| `ValueError: Target is multiclass but average='binary'` | Default F1 only handles two classes | Added `average='weighted'` |
| Large file / slow upload | Random Forests with many trees produce big model files | Uploaded with `curl` from a terminal |

---

## How to run it

```bash
conda create -n ai python=3.11 -y
conda activate ai
pip install pandas numpy scikit-learn joblib jupyterlab
```

1. Download [KDD_dataset.zip](https://cdn.services-k8s.prod.aws.htb.systems/content/modules/292/KDD_dataset.zip), unzip it and place `KDD+.txt` in this folder.
2. Run the Python modules from inside this folder:

```bash
python training_model.py      # trains, evaluates, saves network_anomaly_detection_model.joblib
python upload_model.py network_anomaly_detection_model.joblib http://<TARGET_IP>:<PORT>/api/upload
```

---

## Limitations and what I'd try next

- NSL-KDD is based on traffic from 1998, so modern attacks look different. Next I'd try a newer dataset such as CIC-IDS2017.
- Plot `rf.feature_importances_` to see which features drive detection
- Try `class_weight='balanced'` to improve recall on the rare attack classes
- Compare with gradient boosting (e.g. XGBoost)

---

## Acknowledgements

- HTB Academy, *Applications of AI in InfoSec* module, for the learning path
- Canadian Institute for Cybersecurity, University of New Brunswick — NSL-KDD dataset
