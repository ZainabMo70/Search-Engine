import streamlit as st
from configs import CONFIGS
from step3_index import load_documents
from step7_8_search import SearchEngine

@st.cache_resource
def get_engine(name):
    return SearchEngine(load_documents(), **CONFIGS[name])

st.title("IR Search Engine")
name = st.sidebar.selectbox("Setting", list(CONFIGS))
k = st.sidebar.slider("Top X", 1, 20, 5)
query = st.text_input("Search")
if query:
    results = get_engine(name).search(query, k)
    if not results:
        st.info("No matching documents.")
    for r in results:
        st.markdown(f"**{r['rank']}. [{r['title']}]({r['url']})** · score {r['score']}")
        st.text(r["snippet"])
