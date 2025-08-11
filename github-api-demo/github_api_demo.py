
#!/usr/bin/env python3
"""GitHub API Demo
Fetches public repos for a user/org and prints a simple report:
- repo name
- stars
- primary language
- last update date
- URL

Usage:
    python github_api_demo.py --user octocat
    python github_api_demo.py --org open-metadata
"""
import argparse
import sys
import requests
from typing import Optional, List

GITHUB_API = "https://api.github.com"

def fetch_repos(user: Optional[str]=None, org: Optional[str]=None) -> List[dict]:
    assert (user is None) ^ (org is None), "Use either --user or --org (but not both)."
    repos = []
    page = 1
    endpoint = f"{GITHUB_API}/users/{user}/repos" if user else f"{GITHUB_API}/orgs/{org}/repos"
    while True:
        resp = requests.get(endpoint, params={"per_page": 100, "page": page})
        if resp.status_code != 200:
            raise SystemExit(f"GitHub API error {resp.status_code}: {resp.text}")
        batch = resp.json()
        if not batch:
            break
        repos.extend(batch)
        page += 1
    return repos

def print_report(items: List[dict]):
    if not items:
        print("No repositories found.")
        return
    # Sort by stargazers_count desc
    items_sorted = sorted(items, key=lambda r: r.get("stargazers_count", 0), reverse=True)
    print(f"Found {len(items_sorted)} repositories. Top 10 by stars:\n")
    for r in items_sorted[:10]:
        name = r.get("name")
        stars = r.get("stargazers_count")
        lang = r.get("language")
        updated = r.get("updated_at")
        url = r.get("html_url")
        print(f"⭐ {stars:>4} | {name:<35} | {lang or '-':<12} | updated {updated} | {url}")

def main():
    parser = argparse.ArgumentParser(description="Simple GitHub API demo for Sales Engineering use-cases.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--user", help="GitHub username")
    group.add_argument("--org", help="GitHub organization")
    parser.add_argument("--token", help="GitHub token (optional, increases rate limits)", default=None)
    args = parser.parse_args()

    # Optional token auth
    if args.token:
        # Set default auth header for requests
        requests_session = requests.Session()
        requests_session.headers.update({"Authorization": f"Bearer {args.token}"})
        requests_get = requests_session.get
    else:
        requests_get = requests.get

    # Monkey-patch requests.get in fetch_repos when token provided
    global requests
    class _Req:
        get = requests_get
    requests = _Req()

    repos = fetch_repos(user=args.user, org=args.org)
    print_report(repos)

if __name__ == "__main__":
    main()
