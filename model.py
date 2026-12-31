"""Original cells 2–13, with one cached fit per dataset per process."""

from functools import lru_cache
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline


def train(path):
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError("Choose your original spam.csv (v1, v2).")
    return fit(path, sha256(path.read_bytes()).hexdigest())


@lru_cache(maxsize=1)
def fit(path, digest):
    df = pd.read_csv(path, encoding="latin-1")
    if not {"v1", "v2"} <= set(df):
        raise ValueError("Expected v1 labels and v2 messages in spam.csv.")
    df = df[["v1", "v2"]].dropna().drop_duplicates().copy()
    df.columns = ["label", "message"]
    df.label = df.label.astype(str).str.strip().str.lower()
    df.message = df.message.astype(str).str.strip()
    df = df[df.label.isin(["ham", "spam"]) & df.message.ne("")]
    y = df.label.map({"ham": 0, "spam": 1})
    if min(y.value_counts().reindex([0, 1], fill_value=0)) < 5:
        raise ValueError(
            "Supply the full dataset with both spam and ham (at least five each)."
        )
    x, t, a, b = train_test_split(
        df.message, y, test_size=0.20, random_state=42, stratify=y
    )
    pipe = Pipeline(
        [
            ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1, 2))),
            ("classifier", MultinomialNB()),
        ]
    )
    pipe.fit(x, a)
    pred = pipe.predict(t)
    report = classification_report(
        b, pred, target_names=["ham", "spam"], output_dict=True, zero_division=0
    )
    return pipe, dict(
        dataset=path.name,
        train=len(x),
        test=len(t),
        accuracy=float(accuracy_score(b, pred)),
        report=report,
        matrix=confusion_matrix(b, pred, labels=[0, 1]).tolist(),
        counts=y.value_counts().sort_index().tolist(),
    )


def predict(pipe, texts):
    features = pipe[0].transform(texts)
    probs = pipe[1].predict_proba(features)
    labels = pipe[1].predict(features)
    return [
        dict(preview=t[:80], spam=int(y), p=float(p), h=float(h), unknown=bool(z == 0))
        for t, y, (h, p), z in zip(texts, labels, probs, np.diff(features.indptr))
    ]
