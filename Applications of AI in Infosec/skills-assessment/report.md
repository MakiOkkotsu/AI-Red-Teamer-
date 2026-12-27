# Assessment report: movie review sentiment classifier

## Scope

The skills assessment for the *Applications of AI in InfoSec* module: build a model that classifies movie reviews as positive or negative, then submit it to the course's evaluation server.

## Data

IMDB movie reviews loaded from `test.json`: 25,000 reviews, or 24,801 after removing duplicates. The classes are balanced (12,440 positive and 12,361 negative).

## Approach

1. Removed duplicate and empty reviews.
2. Split the data 80/20, keeping the same share of each class (seed 1337).
3. Turned the text into TF-IDF features using single words and word pairs, with up to 80,000 features.
4. Trained a linear support vector machine (`LinearSVC`, `C=0.5`).
5. Retrained on all the data and submitted the saved model.

## Results

| Measured on | Accuracy | F1 |
|---|:---:|:---:|
| My held-out split (4,961 reviews) | **91.94%** | **0.920** |
| Evaluation server | 100% | not shown here |

| Class | Precision | Recall | F1 | Reviews |
|---|:---:|:---:|:---:|:---:|
| Negative | 0.92 | 0.91 | 0.92 | 2,473 |
| Positive | 0.92 | 0.92 | 0.92 | 2,488 |

The model does about equally well on both classes.

## Limitations

- **The 100% server score is probably not a fair measure.** The final model was trained on `test.json`. If the server tests with reviews from that file, the model had already seen them. I treat 91.94% as the better estimate.
- `train.json` was not used in this run.
- I recorded one model setup, so I can't say how it compares with other classifiers or settings.

## Recommendations

1. Train on `train.json` and keep `test.json` only for the final score.
2. Remove any training reviews that also appear in the test data.
3. Compare `LinearSVC` with Logistic Regression and Naive Bayes.
4. Load saved `.joblib` files only from trusted sources, since loading one can run code.

## What I learned

A simple linear model on TF-IDF features works well on long, informal reviews. A perfect score is a reason to check which data the model was trained on.
