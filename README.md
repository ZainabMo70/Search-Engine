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
