
import re

import pandas as pd


def analyze_text(text: str) -> dict:
    """Calculate basic statistics for a text."""
    words = re.findall(r"\b\w+\b", text.lower())

    return {
        "characters": len(text),
        "words": len(words),
        "unique_words": len(set(words)),
        "average_word_length": (
            round(sum(map(len, words)) / len(words), 2)
            if words else 0
        ),
    }


def analyze_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Apply text analysis to every row in a dataset."""
    results = df["text"].apply(analyze_text)

    return pd.concat(
        [df[["id"]], pd.DataFrame(results.tolist())],
        axis=1,
    )
