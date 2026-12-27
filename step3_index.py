"""Step 3: inverted index  term -> {doc_id: tf}"""
import json
from collections import Counter, defaultdict
from step2_preprocess import preprocess

def load_documents(path="documents.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def build_index(docs, title_weight=1, **options):
    index = defaultdict(dict)
    for d in docs:
        text = (d["title"] + " ") * title_weight + d["text"]
        for term, tf in Counter(preprocess(text, **options)).items():
            index[term][d["id"]] = tf
    return dict(index)
