"""Step 2: tokenize, normalize, remove stop words, stem"""
import re
from functools import lru_cache
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

stem = lru_cache(maxsize=None)(PorterStemmer().stem)

def preprocess(text, use_stem=True, use_stop=True):
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    if use_stop:
        tokens = [t for t in tokens if t not in ENGLISH_STOP_WORDS]
    return [stem(t) for t in tokens] if use_stem else tokens
