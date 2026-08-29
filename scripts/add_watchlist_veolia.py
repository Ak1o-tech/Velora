"""Veolia (VIE.PA) zur Watchlist hinzufügen.

Aufruf (im venv, vom Repo-Root):
    python scripts/add_watchlist_veolia.py
"""

import json
from datetime import datetime
from pathlib import Path

WATCHLIST_PATH = Path(__file__).parent.parent / "config" / "watchlist.json"

with open(WATCHLIST_PATH) as f:
    watchlist = json.load(f)

TICKER = "VIE.PA"
NAME = "Veolia"

entries = watchlist.setdefault("watchlist", [])
if any(w.get("ticker") == TICKER for w in entries):
    print(f"{TICKER} ist bereits auf der Watchlist.")
else:
    entries.append({"ticker": TICKER, "name": NAME})
    watchlist["last_updated"] = datetime.now().strftime("%Y-%m-%d")
    with open(WATCHLIST_PATH, "w") as f:
        json.dump(watchlist, f, indent=2, ensure_ascii=False)
    print(f"{NAME} ({TICKER}) zur Watchlist hinzugefügt.")
