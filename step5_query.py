"""Step 5: same preprocessing for the query, then a TF-IDF query vector"""
from collections import Counter
from step2_preprocess import preprocess
from step4_vectors import weight

def query_vector(query, index, n, **options):
    counts = Counter(preprocess(query, **options))
    return {t: weight(tf, len(index[t]), n) for t, tf in counts.items() if t in index}
