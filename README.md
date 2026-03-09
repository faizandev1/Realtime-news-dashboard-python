# Faizan News — AI-Powered Real-Time News Aggregator Dashboard

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.0%2B-black?logo=flask)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Sources](https://img.shields.io/badge/News%20Sources-25%2B-red)](https://github.com)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)](https://github.com)

> A self-hosted, open-source, AI-powered news aggregator that fetches real-time headlines
> from 25+ trusted global sources — all in one clean Google News-style dashboard.
> No API keys. No subscriptions. Runs entirely on your machine.

---
<img width="1906" height="878" alt="2322" src="https://github.com/user-attachments/assets/b39f2d8e-2aea-4f8c-971b-86c0ded0753e" />
<img width="1919" height="887" alt="2" src="https://github.com/user-attachments/assets/37ea5611-a8a0-41d9-8cb9-f418590e8a0e" />

## What Is Faizan News?

**Faizan News** is a locally-hosted news dashboard built with Python and Flask.
It fetches live RSS feeds from the world's most trusted news publishers — BBC, CNN,
Al Jazeera, Reuters, The Guardian, TechCrunch, NASA, ESPN, CNBC, Forbes, Wired,
New York Times and many more — then displays everything in a clean, fast,
Google News-style interface directly in your browser.

The built-in AI engine automatically categorizes every article, detects trending
topics, removes duplicate stories, and ranks search results by relevance using
BM25 scoring — no internet connection to any AI service required.

---

## Key Features

- **Real-Time Headlines** — fetches fresh news from 25+ global sources simultaneously
- **AI Categorization** — automatically sorts articles into World, Technology, Business, Sports, Science, Health
- **BM25 Smart Search** — type any keyword and get relevance-ranked results instantly
- **Trending Topics** — live detection of the most-discussed keywords right now
- **Duplicate Removal** — Jaccard similarity algorithm removes near-duplicate stories
- **In-App Article Reader** — read full articles inside the dashboard, no browser switching
- **Article Images** — thumbnail images loaded for every article that provides them
- **Live Ticker** — breaking headlines scrolling in real time at the bottom
- **Auto Refresh** — news updates automatically every 5 minutes
- **Zero Crash Design** — Flask + browser architecture, never freezes or closes unexpectedly
- **Self-Hosted** — your data never leaves your machine
- **No API Keys Required** — works entirely on public RSS feeds

---

## News Sources Included

| Publisher       | Category    |
|-----------------|-------------|
| BBC News        | World       |
| BBC Technology  | Technology  |
| BBC Sport       | Sports      |
| BBC Science     | Science     |
| BBC Health      | Health      |
| CNN             | World       |
| CNN Technology  | Technology  |
| Al Jazeera      | World       |
| The Guardian    | World       |
| Guardian Tech   | Technology  |
| Guardian Sport  | Sports      |
| Reuters         | World       |
| TechCrunch      | Technology  |
| Ars Technica    | Technology  |
| Wired           | Technology  |
| CNBC            | Business    |
| Forbes          | Business    |
| ESPN            | Sports      |
| NASA            | Science     |
| Science Daily   | Science     |
| New Scientist   | Science     |
| WHO             | Health      |
| NY Times World  | World       |
| NY Times Tech   | Technology  |

---

## Technology Stack

| Layer        | Technology      | Purpose                                           |
|--------------|-----------------|---------------------------------------------------|
| Backend      | Python 3.8+     | Core runtime and logic                            |
| Web Server   | Flask           | Local HTTP server, REST API endpoints             |
| RSS Parsing  | feedparser      | Parse XML/Atom/RSS feeds from all news sources    |
| HTTP Client  | requests        | Fetch RSS feeds with concurrent threading         |
| Concurrency  | ThreadPoolExecutor | Fetch 25 sources simultaneously in under 15s  |
| Date Parsing | python-dateutil | Parse dozens of date formats from RSS feeds       |
| AI Search    | BM25 Algorithm  | Relevance scoring for search queries              |
| AI Classify  | TF-IDF Keywords | Auto-categorize articles by topic                 |
| Deduplication| Jaccard Similarity | Remove near-duplicate headlines                |
| Trending     | TF-IDF + Recency Boost | Surface most-discussed keywords now       |
| Frontend     | HTML5 + CSS3    | Clean Google News-style responsive UI             |
| JavaScript   | Vanilla JS      | Live search, polling, in-app reader, ticker       |
| Architecture | Client-Server   | Flask serves JSON API, browser renders UI         |

---

## How It Works

```
┌─────────────────────────────────────────────────────────┐
│                      Faizan News                        │
│                                                         │
│  ┌──────────────┐    ┌───────────────────────────────┐  │
│  │  25+ RSS     │    │        AI Engine              │  │
│  │  Feeds       │───▶│  • Categorize (TF-IDF)        │  │
│  │              │    │  • Deduplicate (Jaccard)       │  │
│  │  BBC, CNN,   │    │  • Trending (Recency Boost)    │  │
│  │  Al Jazeera, │    │  • Search (BM25)               │  │
│  │  Reuters...  │    └───────────────────────────────┘  │
│  └──────────────┘                   │                   │
│                                     ▼                   │
│                         ┌───────────────────┐           │
│                         │   Flask REST API  │           │
│                         │  /api/articles    │           │
│                         │  /api/trending    │           │
│                         │  /api/status      │           │
│                         └───────────────────┘           │
│                                     │                   │
│                                     ▼                   │
│                    ┌────────────────────────────┐       │
│                    │   Browser Dashboard        │       │
│                    │   Google News-style UI     │       │
│                    │   • Category tabs          │       │
│                    │   • Live search            │       │
│                    │   • In-app reader          │       │
│                    │   • Trending sidebar       │       │
│                    │   • Breaking ticker        │       │
│                    └────────────────────────────┘       │
└─────────────────────────────────────────────────────────┘
```

---

## Installation

### Requirements
- Python 3.8 or higher
- Internet connection (for fetching news)

### Windows

1. Install Python from [python.org](https://www.python.org/downloads/)
   — make sure to check **"Add Python to PATH"** during install

2. Double-click **`START.bat`**

That's it. The browser opens automatically.

### macOS / Linux

```bash
git clone https://github.com/YOUR_USERNAME/faizan-news-ai-dashboard.git
cd faizan-news-ai-dashboard
pip3 install -r requirements.txt
python3 app.py
```

### Manual Install (all platforms)

```bash
pip install flask feedparser requests python-dateutil
python app.py
```

Browser opens at **http://localhost:5050**

---

## API Endpoints

Faizan News exposes a simple REST API you can use from any other app:

| Endpoint              | Method | Description                              |
|-----------------------|--------|------------------------------------------|
| `/api/articles`       | GET    | All articles (supports `?cat=` `?q=`)    |
| `/api/trending`       | GET    | Top 15 trending keywords right now       |
| `/api/status`         | GET    | Loading state, article count, sources    |
| `/api/refresh`        | POST   | Trigger manual news refresh              |

**Example:**
```bash
curl "http://localhost:5050/api/articles?cat=Technology&q=artificial+intelligence"
```

---

## Project Structure

```
faizan-news-ai-dashboard/
│
├── app.py                  # Main Flask application + AI engine + RSS fetcher
├── requirements.txt        # Python dependencies
├── START.bat               # Windows one-click launcher
├── start.sh                # macOS/Linux launcher
│
└── templates/
    └── index.html          # Complete frontend (HTML + CSS + JavaScript)
```

---

## Roadmap

- [ ] Bookmarks — save articles to read later
- [ ] Email digest — send daily top headlines to your inbox
- [ ] Dark mode — toggle between light and dark themes
- [ ] Custom sources — add your own RSS feed URLs
- [ ] Desktop notifications — alert on breaking news keywords
- [ ] Export to PDF — save any article as PDF
- [ ] Multi-language sources — Arabic, French, Spanish news

---

## Why This Project?

Most news aggregators require you to:
- Pay for an API key (NewsAPI, etc.)
- Share your reading data with a third party
- Install a bloated app that crashes

**Faizan News** is different. It runs on your own machine, uses only public RSS feeds
that every major publisher provides for free, and never sends your data anywhere.
The AI features (search, categorization, trending) all run locally in Python — no
calls to OpenAI, Google, or any external AI service.

---

## License

MIT License — free to use, modify, and distribute.

---

## Author

Built by **Faizan** — a self-hosted news platform for people who want all the
world's news in one place, without giving up their privacy.

---

*Keywords: news aggregator python, rss feed reader python, flask news dashboard,
real-time news app, self-hosted news reader, google news clone python,
ai news categorization, bbc cnn rss aggregator, open source news dashboard,
local news reader python flask*
