import requests

IPMA_BASE = "https://api.ipma.pt/open-data/forecast/meteorology/cities/daily/"

def fetch_ipma_daily(local_id: int) -> dict:
    url = f"{IPMA_BASE}{local_id}.json"
    resp = requests.get(url, timeout=5)
    resp.raise_for_status()
    return resp.json()
