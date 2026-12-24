"""Load the SMS Spam Collection dataset and remove duplicate messages."""

import pandas as pd

DATA_PATH = "sms_spam_collection/SMSSpamCollection"


def load_sms_data(path: str = DATA_PATH) -> pd.DataFrame:
    """Read the tab-separated file (no header row) and drop duplicates.

    Duplicates are removed so the same message can't land in both the
    training and test folds, which would inflate the score (data leakage).
    """
    df = pd.read_csv(path, sep="\t", header=None, names=["label", "message"])
    print(f"Loaded {len(df)} messages")
    df = df.drop_duplicates()
    print(f"{len(df)} messages after removing duplicates")
    print(df["label"].value_counts())
    return df


if __name__ == "__main__":
    load_sms_data()
