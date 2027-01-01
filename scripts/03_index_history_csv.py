"""Index history as CSV: python 03_index_history_csv.py [index-key] [asset-id] > history.csv"""
import csv
import datetime
import sys

from pulse_http import get

key = sys.argv[1] if len(sys.argv) > 1 else "discussion"
coin = sys.argv[2] if len(sys.argv) > 2 else "bitcoin"
points = get("/index/" + key, coin=coin, tf="1h")  # [[unix_time, value], ...]
if not points:
    # an unknown key or asset is answered with HTTP 200 and an empty list
    sys.exit("no data for index %r of %r: check the key with 08_list_indices.py" % (key, coin))
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["time_utc", key])
for t, v in points:
    w.writerow([datetime.datetime.fromtimestamp(t, datetime.timezone.utc).isoformat(), v])
