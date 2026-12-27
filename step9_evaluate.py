"""Step 9: python step9_evaluate.py judge   (once, by hand)
           python step9_evaluate.py         (metrics)"""
import json, sys
from configs import CONFIGS
from step3_index import load_documents
from step7_8_search import SearchEngine

QUERIES = ["search engine ranking", "neural networks training", "relational database query",
           "network protocols", "encryption of data", "supervised classification",
           "malware attacks", "transaction processing", "wireless communication", "text indexing"]

def judge(docs):
    """Pool the top 10 of every config, then you decide which are relevant."""
    engines = [SearchEngine(docs, **c) for c in CONFIGS.values()]
    qrels = {}
    for q in QUERIES:
        pool = sorted({d for e in engines for d, _ in e.rank(q)[:10]})
        print(f"\n=== {q}")
        qrels[q] = [d for d in pool
                    if input(f"{engines[0].docs[d]['title']} - relevant? (y/n) ").lower() == "y"]
        with open("qrels.json", "w") as f:
            json.dump(qrels, f)

def metrics(ranked, relevant, k=5):
    hits, precisions, rr = 0, [], 0
    for i, d in enumerate(ranked, 1):
        if d in relevant:
            hits += 1
            precisions.append(hits / i)
            rr = rr or 1 / i
    top10 = len(set(ranked[:10]) & relevant)
    return {"P@10": top10 / 10, "R@10": top10 / len(relevant),
            f"P@{k}": len(set(ranked[:k]) & relevant) / k,
            "MAP": sum(precisions) / len(relevant), "MRR": rr}

def evaluate(engine, qrels):
    rows = [metrics([d for d, _ in engine.rank(q)], set(rel)) for q, rel in qrels.items() if rel]
    return {name: round(sum(r[name] for r in rows) / len(rows), 3) for name in rows[0]}

def load_qrels():
    with open("qrels.json") as f:
        return json.load(f)

if __name__ == "__main__":
    docs = load_documents()
    if "judge" in sys.argv:
        judge(docs)
    else:
        print(evaluate(SearchEngine(docs), load_qrels()))
