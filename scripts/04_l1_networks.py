import sys, requests
h = sys.argv[1] if len(sys.argv) > 1 else "24"
d = requests.get("https://altpulse.pro/api/v1/l1/networks", params={"hours": h}, timeout=30).json()
print("market mentions:", d["market_mentions"])
for n in d["networks"][:10]:
    print(n["name"], {k: n[k] for k in n if k in ("mentions", "share", "d_mentions")})
