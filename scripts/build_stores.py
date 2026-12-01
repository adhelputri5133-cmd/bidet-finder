"""Build stores.json: every 7-ELEVEN in Taiwan, with whether it has a public toilet.

Source: the store file behind uniopen.com's store map (統一超商), downloaded once per run.
Usage: python scripts/build_stores.py uniopen_stores.json stores.json
Output: {"updated", "source", "stores": [[id, lat, lon, name, addr, toilets], ...]}
toilets: "yes" if the store lists the toilet service (code 02), else "no".
"""
import json, sys, datetime

TOILET = "02"

src = json.load(open(sys.argv[1], encoding="utf-8"))
out = []
for s in src:
    if s.get("type") != "7-11":
        continue
    loc = s.get("loc") or []
    if len(loc) != 2 or not loc[0] or not loc[1]:
        continue
    lon, lat = float(loc[0]), float(loc[1])
    if not (21 < lat < 27 and 118 < lon < 123):
        continue
    name = "7-ELEVEN " + str(s.get("name", "")).strip()
    if not name.endswith("門市"):
        name += "門市"
    out.append(["u" + str(s["id"]), round(lat, 6), round(lon, 6), name,
                str(s.get("address", "")).strip(), "yes" if TOILET in (s.get("services") or []) else "no"])

if len(out) < 5000:
    sys.exit("only %d stores parsed; source format may have changed, keeping the old list" % len(out))
out.sort(key=lambda r: r[0])
json.dump({"updated": datetime.date.today().isoformat(), "source": "uniopen（統一超商）",
           "stores": out}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "stores,", sum(r[5] == "yes" for r in out), "with toilets")
