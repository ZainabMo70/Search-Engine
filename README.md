# IR Search Engine

A search engine over 120 English Wikipedia articles, built for the Information Retrieval course. It covers crawling, preprocessing, indexing, ranking and evaluation.

## Pipeline

Crawl → Preprocess → Inverted index → TF-IDF / BM25 → Rank → Evaluate

## Project files

| File | Purpose |
|---|---|
| `step1_crawl.py` | Crawls Wikipedia into `documents.json` |
| `step2_preprocess.py` | Tokenization, lowercasing, stop-word removal, Porter stemming |
| `step3_index.py` | Inverted index: `term -> {doc_id: tf}` |
| `step4_vectors.py` | TF-IDF document vectors: `(1 + log tf) * log(N / df)` |
| `step5_query.py` | Query preprocessing and query vector |
| `step6_similarity.py` | Cosine similarity and BM25 |
| `step7_8_search.py` | Ranking and top-X results with title, URL and snippet |
| `step9_evaluate.py` | Relevance judging and metrics |
| `step10_optimize.py` | Compares five settings |
| `configs.py` | The settings being compared |
| `app.py` | Streamlit interface |

## Setup (Windows PowerShell)

```powershell
python -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Usage

```powershell
venv\Scripts\python.exe step1_crawl.py            # collect the documents
venv\Scripts\python.exe step7_8_search.py         # search in the terminal
venv\Scripts\python.exe -m streamlit run app.py   # web interface
```

## Evaluation

```powershell
venv\Scripts\python.exe step9_evaluate.py judge   # judge results (y/n), saves qrels.json
venv\Scripts\python.exe step9_evaluate.py         # metrics for plain TF-IDF
venv\Scripts\python.exe step10_optimize.py        # compare all settings
```

If you crawl again, redo the judging, because document IDs can change.

## Results

10 test queries, with judgments pooled from the top 10 results of every setting.

| Setting | P@5 | P@10 | R@10 | MAP | MRR |
|---|---|---|---|---|---|
| TF-IDF | 0.88 | 0.86 | 0.768 | 0.891 | 1.0 |
| TF-IDF, no stemming | 0.92 | 0.87 | 0.776 | 0.867 | 1.0 |
| TF-IDF, keep stop words | 0.88 | 0.86 | 0.768 | 0.890 | 1.0 |
| TF-IDF, title x3 | 0.88 | 0.86 | 0.768 | 0.891 | 1.0 |
| **BM25** | **0.96** | **0.91** | **0.807** | **0.927** | **1.0** |

BM25 scored highest on MAP and was chosen as the best setting.

## Limitations

- English text only.
- Recall is measured against the judged pool, not the whole collection.
- Ten queries is a small test set, so small differences are not conclusive.
- The crawler waits one second between requests but does not check `robots.txt`.

# IR Search Engine
    python -m venv venv
    venv\Scripts\python.exe -m pip install -r requirements.txt
    venv\Scripts\python.exe step1_crawl.py
    venv\Scripts\python.exe step7_8_search.py
    venv\Scripts\python.exe step9_evaluate.py judge
    venv\Scripts\python.exe step9_evaluate.py
    venv\Scripts\python.exe step10_optimize.py
    venv\Scripts\python.exe -m streamlit run app.py
Recall is measured against the pooled documents you judged, not the whole collection.
