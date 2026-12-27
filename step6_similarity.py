"""Step 6: cosine similarity (and BM25 as a bonus)"""
from collections import defaultdict
from math import log, sqrt

def cosine(q, index, vectors, lengths):
    dot = defaultdict(float)
    for term, wq in q.items():
        for doc_id in index[term]:
            dot[doc_id] += wq * vectors[doc_id][term]
    q_len = sqrt(sum(w * w for w in q.values()))
    return {d: s / (q_len * lengths[d]) for d, s in dot.items() if s > 0}

def bm25(terms, index, doc_len, k1=1.5, b=0.75):
    n, avg = len(doc_len), sum(doc_len.values()) / len(doc_len)
    scores = defaultdict(float)
    for term in set(terms):
        postings = index.get(term, {})
        idf = log(1 + (n - len(postings) + 0.5) / (len(postings) + 0.5))
        for d, tf in postings.items():
            scores[d] += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * doc_len[d] / avg))
    return dict(scores)
