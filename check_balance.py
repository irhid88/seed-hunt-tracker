"""Check a BTC prize address balance via mempool.space (public API, no key).

Usage: python check_balance.py bc1q...
Prints funded sats, spent sats, and balance. Never handles private keys.
"""
import sys, json, urllib.request
def check(addr: str):
    url = f"https://mempool.space/api/address/{addr}"
    with urllib.request.urlopen(url, timeout=20) as r:
        d = json.load(r)
    s = d.get("chain_stats", {})
    funded = s.get("funded_txo_sum", 0)
    spent = s.get("spent_txo_sum", 0)
    print(f"address: {addr}")
    print(f"funded: {funded} sats")
    print(f"spent:  {spent} sats")
    print(f"balance: {funded - spent} sats")
    print("status:", "STILL INTACT" if funded - spent > 0 and spent == 0 else "check manually")
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_balance.py <btc-address>")
    else:
        check(sys.argv[1])
