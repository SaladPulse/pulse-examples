import requests
d = requests.get("https://altpulse.pro/api/v1/overview", timeout=20).json()
si = d["salad_social_index"]
print("Social Index", si["value"], si["label"], "(yesterday", si["yesterday"], ", week ago", si["week_ago"], ")")
print("Fear and greed", d["fear_greed"]["value"], d["fear_greed"]["label"])
for c in d["top_trending"][:5]:
    print(" ", c["symbol"], c["discussion"], c["chg_24h"])
