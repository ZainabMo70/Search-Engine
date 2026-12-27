"""The settings compared in step 10"""
CONFIGS = {
    "tfidf": {},
    "tfidf, no stemming": {"use_stem": False},
    "tfidf, keep stop words": {"use_stop": False},
    "tfidf, title x3": {"title_weight": 3},
    "bm25": {"method": "bm25"},
}
