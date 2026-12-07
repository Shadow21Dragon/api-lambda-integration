"""Reusable HTTP client for replaying a website's private JSON API.

Workflow: find the request in DevTools > Network > Fetch/XHR, right-click >
Copy as cURL, then copy the URL / headers / params into config below.
"""
import time
import requests

BASE_URL = "https://REPLACE-ME.example.com"       # site root
ENDPOINT = "/api/REPLACE-ME"                       # path seen in DevTools
HEADERS = {
    # copy only what the server actually needs (try removing headers one by one)
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Referer": BASE_URL + "/",
}


class ApiClient:
    def __init__(self, timeout=15, retries=3):
        self.s = requests.Session()          # keeps cookies between calls
        self.s.headers.update(HEADERS)
        self.timeout = timeout
        self.retries = retries

    def warm_up(self):
        """Many sites set session cookies / tokens on the homepage first."""
        self.s.get(BASE_URL + "/", timeout=self.timeout)

    def get(self, params=None):
        last = None
        for attempt in range(self.retries):
            try:
                r = self.s.get(BASE_URL + ENDPOINT, params=params, timeout=self.timeout)
                r.raise_for_status()
                return r.json()
            except (requests.RequestException, ValueError) as e:
                last = e
                time.sleep(2 ** attempt)     # exponential backoff
        raise RuntimeError(f"request failed after {self.retries} tries: {last}")


def parse(raw: dict) -> dict:
    """Turn the raw API response into the clean shape you want to return."""
    return raw  # TODO: pick the fields you need
