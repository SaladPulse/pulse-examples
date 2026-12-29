from pulse_http import get

d = get("/overview")
si = d["salad_social_index"]
print("Social Index", si["value"], si["label"], "(yesterday %s, week ago %s)" % (si["yesterday"], si["week_ago"]))
print("Fear and greed", d["fear_greed"]["value"], d["fear_greed"]["label"])
for c in d["top_trending"][:5]:
    print(" ", c["symbol"], c["discussion"], round(c["chg_24h"], 2))
