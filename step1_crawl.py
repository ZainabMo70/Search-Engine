"""Step 1: crawl 100+ Wikipedia pages into documents.json"""
import json, time, requests
from collections import deque
from urllib.parse import urljoin
from bs4 import BeautifulSoup

SEEDS = ["https://en.wikipedia.org/wiki/" + t for t in
         ("Information_retrieval", "Machine_learning", "Database", "Computer_network", "Computer_security")]
HEADERS = {"User-Agent": "StudentIRProject/1.0 (university coursework)"}
LIMIT = 120

def crawl():
    queue, seen, docs = deque(SEEDS), set(SEEDS), []
    while queue and len(docs) < LIMIT:
        url = queue.popleft()
        try:
            r = requests.get(url, headers=HEADERS, timeout=15)
            r.raise_for_status()
        except requests.RequestException as e:
            print("skip", url, e); continue
        soup = BeautifulSoup(r.text, "html.parser")
        body = soup.select_one("#mw-content-text")
        if not body or not soup.h1:
            continue
        paragraphs = body.find_all("p")
        text = " ".join(p.get_text(" ", strip=True) for p in paragraphs)
        if len(text) > 500:
            docs.append({"id": len(docs), "url": url, "title": soup.h1.get_text(strip=True), "text": text})
            print(len(docs), docs[-1]["title"])
        # at most 15 links per page, to keep the topics varied
        added = 0
        for a in (a for p in paragraphs for a in p.find_all("a", href=True)):
            link = urljoin(url, a["href"].split("#")[0])
            name = link.removeprefix("https://en.wikipedia.org/wiki/")  # works for any href style
            if name != link and ":" not in name and "?" not in name and link not in seen:
                seen.add(link); queue.append(link); added += 1
                if added == 15: break
        time.sleep(1)  # be polite
    print("Saved", len(docs), "pages")
    with open("documents.json", "w", encoding="utf-8") as f:
        json.dump(docs, f, ensure_ascii=False)

if __name__ == "__main__":
    crawl()