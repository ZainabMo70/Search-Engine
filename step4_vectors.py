"""Step 4: TF-IDF document vectors, w = (1 + log tf) * log(N / df)"""
from collections import defaultdict
from math import log10, sqrt

def weight(tf, df, n):
    return (1 + log10(tf)) * log10(n / df)

def build_vectors(index, n):
    vectors = defaultdict(dict)
    for term, postings in index.items():
        for doc_id, tf in postings.items():
            vectors[doc_id][term] = weight(tf, len(postings), n)
    lengths = {d: sqrt(sum(w * w for w in v.values())) for d, v in vectors.items()}
    return vectors, lengths
