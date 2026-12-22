import csv, sys, datetime, requests
key = sys.argv[1] if len(sys.argv) > 1 else "discussion"
coin = sys.argv[2] if len(sys.argv) > 2 else "bitcoin"
d = requests.get("https://altpulse.pro/api/v1/index/" + key, params={"coin": coin, "tf": "1h"}, timeout=30).json()
pts = d  # list of [unix_time, value]
w = csv.writer(sys.stdout)
w.writerow(["time_utc", key])
for p in pts:
    t, v = p[0], p[1]
    w.writerow([datetime.datetime.fromtimestamp(t, datetime.timezone.utc).isoformat() if isinstance(t, (int, float)) else t, v])
