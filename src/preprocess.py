from functools import lru_cache

import spacy


@lru_cache(maxsize=1)
def get_nlp():
    """Load the spaCy model only once, the first time it is needed."""
    return spacy.load("en_core_web_sm")


def preprocess_text(text: str) -> str:
    doc = get_nlp()(text.lower())

    tokens = []

    for token in doc:
        if not token.is_stop and not token.is_punct and token.is_alpha:
            tokens.append(token.lemma_)

    return " ".join(tokens)