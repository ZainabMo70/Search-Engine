"""Step 10: compare the settings and keep the best one (by MAP)"""
from configs import CONFIGS
from step3_index import load_documents
from step7_8_search import SearchEngine
from step9_evaluate import evaluate, load_qrels

docs, qrels = load_documents(), load_qrels()
results = {name: evaluate(SearchEngine(docs, **c), qrels) for name, c in CONFIGS.items()}
for name, m in results.items():
    print(f"{name:25}", m)
print("Best:", max(results, key=lambda n: results[n]["MAP"]))
