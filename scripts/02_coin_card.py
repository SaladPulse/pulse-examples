"""Asset card: python 02_coin_card.py [asset-id]"""
import sys

from pulse_http import get

cid = sys.argv[1] if len(sys.argv) > 1 else "bitcoin"
c = get("/coins/" + cid)
print(c["symbol"], c["name"], "rank", c["rank"], "mentions 24h", c["mentions_24h"])
for k in ("discussion", "market_heat", "social_momentum", "hype_velocity", "fear"):
    value = c["idx"].get(k)
    print(" ", k, "no data" if value is None else value)
