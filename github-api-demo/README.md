
# GitHub API Demo (Sales Engineer sample)

Small, clean demo to show how to call a public API, handle pagination, and turn it into a simple value-focused report.

### What it does
- Calls the **GitHub REST API** to fetch public repositories for a user or organization.
- Paginates through results (100 items per page).
- Prints a short report: **stars, name, language, last update, and URL** (sorted by stars).

### Why this is useful in pre-sales
- Quick way to **show integration skills** (APIs, auth tokens, pagination).
- Easy to turn into a **POC narrative** (e.g., ranking assets, flagging stale repos).
- Works **without API keys** (optionally accepts a token to raise rate limits).

---

## Run it locally

```bash
# 1) Create a virtual environment (optional, recommended)
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run (user example)
python github_api_demo.py --user octocat

# 4) Run (org example)
python github_api_demo.py --org open-metadata

# 5) With token (optional, improves rate limits)
export GITHUB_TOKEN=your_token_here
python github_api_demo.py --org open-metadata --token $GITHUB_TOKEN
```

---

## Extend it (ideas)
- Output to **CSV/JSON** for sharing.
- Add filters (e.g., repos updated in the last 90 days).
- Compute **language breakdown** or **top contributors**.
- Turn into a tiny **Flask** app with a form to input user/org.
