import sys, requests
h = sys.argv[1] if len(sys.argv) > 1 else "24"
d = requests.get("https://altpulse.pro/api/v1/l1/networks", params={"hours": h}, timeout=30).json()
print("market mentions:", d["market_mentions"])
for n in d["networks"][:10]:
    change = "n/a" if n.get("d_pct") is None else "%+.1f%%" % n["d_pct"]
    print("%-14s share %5.1f%%  mentions %6d  change %s" % (n["name"], n["share"], n["mentions"], change))
