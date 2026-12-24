"""Clean SMS text so the model sees consistent, meaningful words.

Uses NLTK's English stopword list, typed out so it works with no internet
(nltk.download() isn't needed). PorterStemmer needs no download either.

The evaluation server cleans its test messages with NLTK's list, so the
model must be trained with the same list. scikit-learn's ENGLISH_STOP_WORDS
is bigger and removes words like "call" and "please", which lowered the score.
"""

import re

import pandas as pd
from nltk.stem import PorterStemmer

# Same words as nltk.corpus.stopwords.words("english")
STOP_WORDS = set("""i me my myself we our ours ourselves you you're you've you'll you'd your yours
yourself yourselves he him his himself she she's her hers herself it it's its itself they them their
theirs themselves what which who whom this that that'll these those am is are was were be been being
have has had having do does did doing a an the and but if or because as until while of at by for with
about against between into through during before after above below to from up down in out on off over
under again further then once here there when where why how all any both each few more most other some
such no nor not only own same so than too very s t can will just don don't should should've now d ll m
o re ve y ain aren aren't couldn couldn't didn didn't doesn doesn't hadn hadn't hasn hasn't haven
haven't isn isn't ma mightn mightn't mustn mustn't needn needn't shan shan't shouldn shouldn't wasn
wasn't weren weren't won won't wouldn wouldn't""".split())

STEMMER = PorterStemmer()


def clean(text: str) -> str:
    """Lowercase, keep letters plus $ and !, drop stopwords, stem."""
    text = text.lower()
    text = re.sub(r"[^a-z\s$!]", "", text)
    tokens = re.findall(r"[a-z]+|[$!]", text)  # words, plus $ and ! as tokens
    tokens = [STEMMER.stem(t) for t in tokens if t not in STOP_WORDS]
    return " ".join(tokens)


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """Clean every message and turn labels into numbers (ham=0, spam=1)."""
    df = df.copy()
    df["message"] = df["message"].apply(clean)
    # Only map once: mapping 0/1 again with this dict would turn labels into NaN.
    if not pd.api.types.is_numeric_dtype(df["label"]):
        df["label"] = df["label"].map({"ham": 0, "spam": 1})
    if df["label"].isna().any():
        raise ValueError("Found NaN labels; check the label column.")
    return df


if __name__ == "__main__":
    print(clean("Congratulations! You've WON a $1000 gift card. Call now!"))
