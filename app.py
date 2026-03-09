"""
Faizan News — Flask Backend
Run: python app.py
Opens automatically in your browser at http://localhost:5050
"""
import os, re, html, math, threading, webbrowser, time
import requests, feedparser
from datetime import datetime, timezone
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from flask import Flask, jsonify, render_template, request

try:
    from dateutil import parser as _dp; _HAS_DU = True
except ImportError:
    _HAS_DU = False

# ─────────────────────────────────────────────────────────────
#  Config
# ─────────────────────────────────────────────────────────────
SOURCES = [
    {"name":"BBC News",       "url":"http://feeds.bbci.co.uk/news/rss.xml",                         "cat":"World",      "color":"#c0392b"},
    {"name":"BBC Tech",       "url":"http://feeds.bbci.co.uk/news/technology/rss.xml",               "cat":"Technology", "color":"#c0392b"},
    {"name":"BBC Sport",      "url":"http://feeds.bbci.co.uk/sport/rss.xml",                         "cat":"Sports",     "color":"#c0392b"},
    {"name":"BBC Science",    "url":"http://feeds.bbci.co.uk/news/science_and_environment/rss.xml",  "cat":"Science",    "color":"#c0392b"},
    {"name":"BBC Health",     "url":"http://feeds.bbci.co.uk/news/health/rss.xml",                   "cat":"Health",     "color":"#c0392b"},
    {"name":"CNN",            "url":"http://rss.cnn.com/rss/edition.rss",                            "cat":"World",      "color":"#b71c1c"},
    {"name":"CNN Tech",       "url":"http://rss.cnn.com/rss/cnn_tech.rss",                           "cat":"Technology", "color":"#b71c1c"},
    {"name":"Al Jazeera",     "url":"https://www.aljazeera.com/xml/rss/all.xml",                     "cat":"World",      "color":"#e65100"},
    {"name":"The Guardian",   "url":"https://www.theguardian.com/world/rss",                         "cat":"World",      "color":"#1565c0"},
    {"name":"Guardian Tech",  "url":"https://www.theguardian.com/technology/rss",                    "cat":"Technology", "color":"#1565c0"},
    {"name":"Guardian Sport", "url":"https://www.theguardian.com/sport/rss",                         "cat":"Sports",     "color":"#1565c0"},
    {"name":"Reuters",        "url":"https://feeds.reuters.com/reuters/topNews",                     "cat":"World",      "color":"#e65100"},
    {"name":"TechCrunch",     "url":"https://techcrunch.com/feed/",                                  "cat":"Technology", "color":"#2e7d32"},
    {"name":"Ars Technica",   "url":"http://feeds.arstechnica.com/arstechnica/index",                "cat":"Technology", "color":"#e65100"},
    {"name":"Wired",          "url":"https://www.wired.com/feed/rss",                                "cat":"Technology", "color":"#212121"},
    {"name":"CNBC",           "url":"https://www.cnbc.com/id/100003114/device/rss/rss.html",         "cat":"Business",   "color":"#1a237e"},
    {"name":"Forbes",         "url":"https://www.forbes.com/real-time/feed2/",                       "cat":"Business",   "color":"#5d4037"},
    {"name":"ESPN",           "url":"https://www.espn.com/espn/rss/news",                            "cat":"Sports",     "color":"#b71c1c"},
    {"name":"NASA",           "url":"https://www.nasa.gov/rss/dyn/breaking_news.rss",                "cat":"Science",    "color":"#0d47a1"},
    {"name":"Science Daily",  "url":"https://www.sciencedaily.com/rss/top/science.xml",              "cat":"Science",    "color":"#1565c0"},
    {"name":"New Scientist",  "url":"https://www.newscientist.com/feed/home/",                       "cat":"Science",    "color":"#2e7d32"},
    {"name":"WHO",            "url":"https://www.who.int/feeds/entity/mediacentre/news/en/rss.xml",  "cat":"Health",     "color":"#00695c"},
    {"name":"NYT World",      "url":"https://rss.nytimes.com/services/xml/rss/nyt/World.xml",        "cat":"World",      "color":"#212121"},
    {"name":"NYT Tech",       "url":"https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml",   "cat":"Technology", "color":"#212121"},
]

KEYWORD_CATS = {
    "Technology": ["tech","ai","artificial intelligence","software","hardware","computer",
        "digital","cyber","robot","algorithm","data","internet","app","startup","silicon",
        "machine learning","blockchain","crypto","quantum","chip","semiconductor","5g",
        "cloud","iphone","android","microsoft","google","apple","meta","nvidia","tesla"],
    "Business":   ["market","stock","economy","financial","bank","trade","investment",
        "profit","revenue","gdp","inflation","company","corporate","shares","nasdaq",
        "dow","wall street","merger","acquisition","ipo","billion","trillion","earnings",
        "recession","employment","unemployment","interest rate","fed"],
    "Sports":     ["football","soccer","basketball","tennis","cricket","olympic",
        "championship","tournament","league","match","game","player","coach","team",
        "score","goal","win","defeat","nba","nfl","premier league","world cup",
        "fifa","formula 1","f1","golf","boxing","ufc","baseball","rugby"],
    "Science":    ["research","study","discovery","space","climate","environment",
        "nasa","scientific","biology","chemistry","physics","genome","experiment",
        "species","asteroid","mars","planet","galaxy","quantum","particle","dna"],
    "Health":     ["health","medical","hospital","disease","vaccine","drug","treatment",
        "doctor","patient","mental health","covid","cancer","virus","medicine",
        "clinical","surgery","pandemic","nutrition","fitness","therapy","fda","who"],
    "World":      ["war","conflict","government","president","minister","election",
        "policy","international","diplomatic","sanctions","peace","protest","crisis",
        "summit","treaty","nato","un","military","refugee","border","invasion"],
}

_UA  = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
_IMG = re.compile(r'<img[^>]+src=["\']([^"\']{10,})["\']', re.I)
_SW  = {"the","a","an","and","or","but","in","on","at","to","for","of","with","by","from",
        "is","are","was","were","be","been","have","has","had","do","does","did","will",
        "would","could","should","this","that","it","they","we","you","he","she","i",
        "said","say","also","just","more","new","first","last","one","two","not","no"}

# ─────────────────────────────────────────────────────────────
#  Shared state
# ─────────────────────────────────────────────────────────────
_state = {
    "articles":  [],
    "trending":  [],
    "loading":   True,
    "progress":  0,
    "total":     len(SOURCES),
    "done_srcs": 0,
    "last_updated": None,
    "error":     None,
}
_lock = threading.Lock()

# ─────────────────────────────────────────────────────────────
#  Fetcher helpers
# ─────────────────────────────────────────────────────────────
def _clean(t):
    if not t: return ""
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()

def _img(entry):
    for attr in ("media_thumbnail", "media_content"):
        v = getattr(entry, attr, None)
        if isinstance(v, list) and v:
            u = v[0].get("url", "")
            if u.startswith("http"): return u
    for e in getattr(entry, "enclosures", []):
        u = e.get("href", "") or e.get("url", "")
        if u.startswith("http") and "image" in e.get("type", "image"): return u
    for attr in ("summary", "description"):
        raw = getattr(entry, attr, "") or ""
        m = _IMG.search(raw)
        if m and m.group(1).startswith("http"): return m.group(1)
    if hasattr(entry, "content"):
        for c in entry.content:
            m = _IMG.search(c.get("value", ""))
            if m and m.group(1).startswith("http"): return m.group(1)
    return ""

def _date(entry):
    for attr in ("published_parsed", "updated_parsed"):
        t = getattr(entry, attr, None)
        if t:
            try: return datetime(*t[:6], tzinfo=timezone.utc)
            except: pass
    for attr in ("published", "updated"):
        s = getattr(entry, attr, None)
        if s and _HAS_DU:
            try:
                d = _dp.parse(s)
                return d.replace(tzinfo=timezone.utc) if not d.tzinfo else d
            except: pass
    return datetime.now(timezone.utc)

def _ago(dt):
    try:
        s = int((datetime.now(timezone.utc) -
                 (dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc))).total_seconds())
        if s < 0:    return "Just now"
        if s < 60:   return f"{s}s ago"
        if s < 3600: return f"{s//60}m ago"
        if s < 86400:return f"{s//3600}h ago"
        return f"{s//86400}d ago"
    except: return "Recently"

def _categorize(art):
    text  = (art.get("title","") + art.get("summary","")).lower()
    title = art.get("title","").lower()
    sc = {}
    for cat, kws in KEYWORD_CATS.items():
        sc[cat] = sum(3 if kw in title else 1 for kw in kws if kw in text)
    best = max(sc.values(), default=0)
    return max(sc, key=sc.get) if best > 0 else art.get("cat", "World")

def _fetch_one(src):
    arts = []
    try:
        r = requests.get(src["url"], headers=_UA, timeout=12)
        r.raise_for_status()
        feed = feedparser.parse(r.content)
        for e in feed.entries[:20]:
            t = _clean(getattr(e, "title", ""))
            if not t or len(t) < 8: continue
            summary = _clean(
                getattr(e,"summary","") or getattr(e,"description","") or
                (e.content[0].get("value","") if hasattr(e,"content") else ""))
            if len(summary) > 400: summary = summary[:397] + "..."
            pub = _date(e)
            arts.append({
                "title":   t,
                "summary": summary,
                "link":    getattr(e, "link", ""),
                "image":   _img(e),
                "source":  src["name"],
                "color":   src["color"],
                "cat":     src["cat"],
                "ai_cat":  src["cat"],
                "pub_ts":  pub.timestamp(),
                "ago":     _ago(pub),
            })
    except Exception as ex:
        print(f"[fetch] {src['name']}: {ex}")
    return arts

def _tok(t):
    return [w for w in re.findall(r"\b[a-z]{3,}\b", t.lower()) if w not in _SW]

def _trending(articles, n=15):
    scores = Counter()
    now = datetime.now(timezone.utc)
    for a in articles:
        age = (now.timestamp() - a.get("pub_ts", now.timestamp())) / 3600
        boost = 3 if age < 2 else 2 if age < 6 else 1.5 if age < 24 else 1
        for w, c in Counter(_tok(a.get("title","") + a.get("summary",""))).items():
            if len(w) >= 4: scores[w] += c * boost
        for w in re.findall(r"\b[A-Z][a-z]{2,}\b", a.get("title","")):
            wl = w.lower()
            if wl not in _SW and len(wl) >= 4: scores[wl] += 3 * boost
    return [w for w, _ in scores.most_common(n)]

def _dedup(articles, thr=0.68):
    out = []; seen = []
    for a in articles:
        w = set(_tok(a.get("title", "")))
        if not w: out.append(a); continue
        if not any(len(w & s) / len(w | s) >= thr for s in seen if w | s):
            out.append(a); seen.append(w)
    return out

def _do_fetch():
    with _lock:
        _state["loading"]   = True
        _state["done_srcs"] = 0
        _state["error"]     = None

    all_arts = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(_fetch_one, s): s for s in SOURCES}
        for f in as_completed(futs):
            result = f.result()
            all_arts.extend(result)
            with _lock:
                _state["done_srcs"] += 1

    # Categorize + dedup + sort
    for a in all_arts:
        a["ai_cat"] = _categorize(a)
    all_arts = _dedup(all_arts)
    all_arts.sort(key=lambda x: x.get("pub_ts", 0), reverse=True)
    all_arts = all_arts[:300]

    with _lock:
        _state["articles"]     = all_arts
        _state["trending"]     = _trending(all_arts)
        _state["loading"]      = False
        _state["last_updated"] = datetime.now().strftime("%H:%M:%S")

def _bg_fetch():
    """Background thread: fetch now, then every 5 minutes."""
    _do_fetch()
    while True:
        time.sleep(300)
        _do_fetch()

# ─────────────────────────────────────────────────────────────
#  Flask app
# ─────────────────────────────────────────────────────────────
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/status")
def api_status():
    with _lock:
        return jsonify({
            "loading":      _state["loading"],
            "done":         _state["done_srcs"],
            "total":        _state["total"],
            "count":        len(_state["articles"]),
            "sources":      len({a["source"] for a in _state["articles"]}),
            "last_updated": _state["last_updated"],
        })

@app.route("/api/articles")
def api_articles():
    cat   = request.args.get("cat", "All")
    query = request.args.get("q", "").strip()
    with _lock:
        arts = list(_state["articles"])

    # Filter by category
    if cat != "All":
        arts = [a for a in arts if a.get("ai_cat") == cat]

    # Search
    if query:
        ql = query.lower()
        scored = []
        for a in arts:
            s = 0
            if ql in a.get("title","").lower():    s += 10
            if ql in a.get("summary","").lower():  s += 5
            if ql in a.get("source","").lower():   s += 3
            if ql in a.get("ai_cat","").lower():   s += 2
            if s > 0: scored.append((s, a))
        scored.sort(key=lambda x: x[0], reverse=True)
        arts = [a for _, a in scored]

    return jsonify(arts)

@app.route("/api/trending")
def api_trending():
    with _lock:
        return jsonify(_state["trending"])

@app.route("/api/refresh", methods=["POST"])
def api_refresh():
    t = threading.Thread(target=_do_fetch, daemon=True)
    t.start()
    return jsonify({"ok": True})

# ─────────────────────────────────────────────────────────────
#  Entry
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n" + "="*50)
    print("  Faizan News — Starting up...")
    print("="*50)
    print("  Fetching news in background...")
    print("  Opening browser at http://localhost:5050")
    print("  Press Ctrl+C to stop")
    print("="*50 + "\n")

    # Start background fetch
    t = threading.Thread(target=_bg_fetch, daemon=True)
    t.start()

    # Open browser after short delay
    def open_browser():
        time.sleep(1.5)
        webbrowser.open("http://localhost:5050")
    threading.Thread(target=open_browser, daemon=True).start()

    # Start Flask (no debug mode = stable)
    app.run(host="127.0.0.1", port=5050, debug=False, use_reloader=False)
