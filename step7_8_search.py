"""Steps 7 and 8: rank the documents and return the top X"""
from collections import Counter
from step2_preprocess import preprocess
from step3_index import build_index, load_documents
from step4_vectors import build_vectors
from step5_query import query_vector
from step6_similarity import cosine, bm25

class SearchEngine:
    def __init__(self, docs, method="tfidf", title_weight=1, use_stem=True, use_stop=True):
        self.docs = {d["id"]: d for d in docs}
        self.method = method
        self.options = {"use_stem": use_stem, "use_stop": use_stop}
        self.index = build_index(docs, title_weight, **self.options)
        self.vectors, self.lengths = build_vectors(self.index, len(docs))
        self.doc_len = Counter()
        for postings in self.index.values():
            self.doc_len.update(postings)

    def rank(self, query):
        if self.method == "bm25":
            scores = bm25(preprocess(query, **self.options), self.index, self.doc_len)
        else:
            q = query_vector(query, self.index, len(self.docs), **self.options)
            scores = cosine(q, self.index, self.vectors, self.lengths)
        return sorted(scores.items(), key=lambda x: (-x[1], x[0]))

    def search(self, query, k=5):
        words = query.lower().split()
        results = []
        for rank, (doc_id, score) in enumerate(self.rank(query)[:k], 1):
            d = self.docs[doc_id]
            low = d["text"].lower()
            start = max(0, min((low.find(w) for w in words if w in low), default=0) - 60)
            results.append({"rank": rank, "score": round(score, 4), "title": d["title"],
                            "url": d["url"], "snippet": d["text"][start:start + 220] + "..."})
        return results

if __name__ == "__main__":
    engine = SearchEngine(load_documents())
    while query := input("\nQuery (Enter to quit): ").strip():
        for r in engine.search(query):
            print(f"{r['rank']}. [{r['score']}] {r['title']}\n   {r['url']}\n   {r['snippet']}")
