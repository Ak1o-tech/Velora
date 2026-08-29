"""Manuelle Positionen aus Broker-Screenshots (29.08.2026) erfassen.

Nutzt add_position_correction() aus portfolio_io.py (File-Lock + atomic write +
Backup), statt portfolio.json direkt zu editieren. Bricht pro Position einzeln
ab, falls der Ticker im Ziel-Account bereits existiert.

Aufruf (im venv, vom Repo-Root):
    python scripts/add_screenshot_positions.py [account]

Ohne Argument wird der Account "banque_populaire" verwendet. Existiert das
Konto noch nicht in portfolio.json, wird es automatisch angelegt (leeres
positions-Array) — alle 5 Positionen stammen laut Nutzer aus demselben Konto.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.delivery.portfolio_io import add_position_correction, portfolio_write_lock

ACCOUNT = sys.argv[1] if len(sys.argv) > 1 else "banque_populaire"

with portfolio_write_lock() as portfolio:
    portfolio.setdefault("accounts", {}).setdefault(ACCOUNT, {"positions": []})

# Ticker korrigiert auf echte Euronext-Paris-Symbole (yfinance-kompatibel):
# Screenshot zeigte "SCHN"/"SGEF" fuer Schneider Electric/Vinci - das sind
# keine gueltigen Paris-Ticker, real sind es SU.PA und DG.PA.
POSITIONS = [
    dict(ticker="LQQ.PA", shares=100, buy_in=9.87,
         name="Lyxor UCITS NASDAQ-100 Daily Leverage"),
    dict(ticker="GPEA.PA", shares=300, buy_in=4.997,
         name="Amundi PEA Global (MSCI ACWI) UCITS Acc"),
    dict(ticker="AL2SI.PA", shares=150, buy_in=33.90,
         name="2CRSi"),
    dict(ticker="SU.PA", shares=3, buy_in=236.50,
         name="Schneider Electric"),
    dict(ticker="DG.PA", shares=12, buy_in=119.80,
         name="Vinci"),
]

for pos in POSITIONS:
    result = add_position_correction(ACCOUNT, currency="EUR", **pos)
    status = "OK" if result.get("ok") else f"FEHLER: {result.get('error')}"
    print(f"  {pos['name']:45s} {pos['ticker']:10s} {pos['shares']:6.1f} Stk @ {pos['buy_in']:.3f} EUR -> {status}")

print("\nFertig.")
