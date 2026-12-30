"""Builds data.json from the tracker's saved rows.
Usage: python3 -I update.py VIDEOS_FILE DAYS_FILE MONEY_FILE
Each file has one JSON object per line: {"id": ..., "data": {...}}.
Only public numbers and earnings are copied; YouTube Studio's private numbers are left out."""
import json, os, sys

def rows(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                o = json.loads(line)
                if "data" in o and "id" in o:
                    out.append({"id": o["id"], **o["data"]})
    return out

P = ("youtube", "tiktok", "instagram")
videos, days, money = (rows(p) for p in sys.argv[1:4])
assert videos and days and money, "a file is empty"
total = lambda v: sum(v.get(p) or 0 for p in P)

out = []
for v in sorted(videos, key=lambda v: (v["released"], v.get("order") or 0), reverse=True):
    r = {"id": v["id"].replace("%2D", "-", 1) if v["id"].startswith("%2D") else v["id"],
         "channel": v["channel"], "title": v["title"], "released": v["released"]}
    for p in P:
        r[p] = v.get(p)
        r[p + "Url"] = v.get(p + "Url")
    r["likes"] = sum(v.get(p + "Likes") or 0 for p in P)
    r["gained"] = None if v.get("previousTotal") is None else total(v) - v["previousTotal"]
    out.append(r)

days.sort(key=lambda d: d["date"])
m = {x["id"]: x for x in money}
cr = m["content-rewards"]
data = {
    "updated": days[-1]["at"],
    "nights": [{"date": d["date"], "total": total(d)} for d in days],
    "videos": out,
    "money": {"contentRewards": {k: cr.get(k) or 0 for k in ("earned", "approved", "pending", "rejected")},
              **{p: (m.get(p) or {}).get("earned") or 0 for p in P}},
}
assert sum(total(v) for v in videos) == data["nights"][-1]["total"], "videos and tonight's total disagree"
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "data.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
print("ok", data["nights"][-1]["total"], len(out), "videos")
