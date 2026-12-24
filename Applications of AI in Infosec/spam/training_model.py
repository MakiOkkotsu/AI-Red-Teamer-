"""Train a Naive Bayes spam classifier, tune it, and save it.

Run:  python training_model.py
"""

import joblib
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import GridSearchCV
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from load_data import load_sms_data
from preprocess_text import preprocess

MODEL_PATH = "spam_detection_model.joblib"


def build_pipeline() -> Pipeline:
    """Bag of words (single words + word pairs) feeding Multinomial Naive Bayes."""
    return Pipeline([
        ("vectorizer", CountVectorizer(min_df=1, max_df=0.9, ngram_range=(1, 2))),
        ("classifier", MultinomialNB()),
    ])


def train(df):
    """Try several smoothing (alpha) values with 5-fold CV, scored on F1."""
    params = {"classifier__alpha": [0.01, 0.1, 0.15, 0.2, 0.25, 0.5, 0.75, 1.0]}
    grid = GridSearchCV(build_pipeline(), params, cv=5, scoring="f1")
    grid.fit(df["message"], df["label"])
    print("Best alpha:", grid.best_params_)
    print(f"Best CV F1: {grid.best_score_:.4f}")
    return grid.best_estimator_


def main():
    df = preprocess(load_sms_data())
    model = train(df)
    joblib.dump(model, MODEL_PATH)
    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
