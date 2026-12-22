import sys, requests
cid = sys.argv[1] if len(sys.argv) > 1 else "bitcoin"
c = requests.get("https://altpulse.pro/api/v1/coins/" + cid, timeout=20).json()
print(c["symbol"], c["name"], "rank", c["rank"], "mentions 24h", c["mentions_24h"])
for k in ("discussion", "market_heat", "social_momentum", "hype_velocity", "fear"):
    print(" ", k, c["idx"].get(k))
