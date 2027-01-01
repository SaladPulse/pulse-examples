"""Every index key and its name: python 08_list_indices.py [word]"""
import sys

from pulse_http import get

word = sys.argv[1].lower() if len(sys.argv) > 1 else ""
rows = [r for r in get("/indices") if word in (r["key"] + " " + r["name"]).lower()]
for r in rows:
    print("%-36s %-10s %s" % (r["key"], r["category"], r["name"]))
print(len(rows), "indices")
