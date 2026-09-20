# 🕷️ Web Scraping Suite — Automated Intelligence, Portal Monitoring & Reconnaissance

> Automated web scraping and web intelligence monitoring suite utilizing headless Selenium WebDriver, BeautifulSoup4 parsing, scheduled recurring site checkers, and network reconnaissance tools (DNS, SSL, headers).

---

## 📐 System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                 Target Sites & Portals                      │
│  ┌──────────────────┐  ┌────────────────┐  ┌──────────────┐ │
│  │ Examination Sites│  │ Hackathon Hubs │  │ Career & Job │ │
│  │ (GATE / IIT)     │  │ (Hack2Skill)   │  │ Portals      │ │
│  └─────────┬────────┘  └───────┬────────┘  └──────┬───────┘ │
└────────────┼───────────────────┼──────────────────┼─────────┘
             │                   │                  │
             ▼                   ▼                  ▼
┌─────────────────────────────────────────────────────────────┐
│                 Scraping & Extraction Engine                │
│  ┌───────────────────────────────────────────────────────┐  │
│  │ Headless Selenium Chrome WebDriver (`autoscrap.py`)   │  │
│  │ • JavaScript-rendered single-page app (SPA) loading   │  │
│  │ • DOM tree serialization & dynamic delay management   │  │
│  └───────────────────────────┬───────────────────────────┘  │
│                              │
│                              ▼
│  ┌───────────────────────────────────────────────────────┐  │
│  │ BeautifulSoup4 Parsing & Keyword Matching             │  │
│  │ • Targeted header & announcement extraction           │  │
│  │ • Sibling node traversal (`h1`..`h6` -> `p`, `ul`)    │  │
│  └───────────────────────────┬───────────────────────────┘  │
└──────────────────────────────┼──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                 Logging, Alerting & Reconnaissance          │
│  ┌─────────────────────────┐     ┌───────────────────────┐  │
│  │ Scheduled Poller        │     │ Network Reconnaissance│  │
│  │ (Daily Cron / Logs)     │     │ (DNS, SSL, Headers)   │  │
│  └─────────────────────────┘     └───────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## ✨ Key Features

- **Headless Dynamic Scraping**: Executes headless Chromium via `webdriver_manager` to bypass client-side rendering bottlenecks and capture dynamically injected notices.
- **Continuous Scheduled Monitoring**: Automated periodic polling inspecting target domains for keywords (`Exam`, `Notices`, `Updates`, `Hackathons`, `Internship`).
- **Semantic DOM Extraction**: Hierarchical sibling parsing extracting targeted notification bodies under matching headings.
- **Deep Network Reconnaissance**: `btflsoup.py` implements DNS resolution, SSL certificate auditing, HTTP header inspection, and asset downloading.
- **Error Trapping & Audit Logging**: Continuous error trapping logging failed network requests and exceptions to `error.log`.

---

## 💻 Tech Stack

| Category | Technology | Description |
|---|---|---|
| **Language** | Python 3.8+ | Primary scraping and automation language |
| **Browser Automation** | Selenium WebDriver & `webdriver_manager` | Headless Chrome browser automation and driver management |
| **HTML Parser** | BeautifulSoup4 (`bs4`) | HTML5/XML DOM parsing and tree traversal |
| **Scheduler** | `schedule` & Python `time` | Recurring periodic task orchestration |
| **HTTP Client** | `requests` & `urllib3` | Low-level HTTP requests and header analysis |

---

## 📋 Prerequisites & System Requirements

- **Python**: v3.8 or higher
- **Google Chrome**: Installed on the host system (for Selenium Chrome driver)
- **Internet Access**: Unrestricted outbound HTTP/HTTPS access to target sites

---

## 🚀 Installation & Quickstart

```bash
# 1. Navigate to the Webscrap workspace
cd "/home/suraj/Suraj/MY_OS/Webscrap"

# 2. Set up Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install required packages
pip install selenium beautifulsoup4 schedule requests webdriver-manager

# 4. Launch the automated website monitor
python autoscrap.py

# 5. Or execute network reconnaissance and deep parsing
python btflsoup.py
```

---

## 📂 Directory Structure

```
Webscrap/
├── autoscrap.py    # Primary scheduled headless Selenium monitoring daemon
├── autoscrp.py     # Alternative lightweight scraping script
├── btflsoup.py     # BeautifulSoup parser with DNS, SSL, and header auditing
├── error.log       # Runtime error and network failure logs
├── log.txt         # Audit trail of matched keywords and discoveries
├── package.json    # Optional Node.js Puppeteer testing package
└── trial.js        # JavaScript headless scraping proof-of-concept
```

---

## 👤 Author & Attribution

- **Author**: Suraj Prakash Surve
- **Project**: Automated Web Scraping & Monitoring Suite
- **License**: Open-Source under the [MIT License](LICENSE)
