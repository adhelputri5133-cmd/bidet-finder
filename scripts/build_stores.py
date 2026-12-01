"""Build stores.json: every 7-ELEVEN in Taiwan from an OpenStreetMap extract.

Usage: python scripts/build_stores.py taiwan-latest.osm.pbf stores.json
Output: {"updated": "...", "stores": [[id, lat, lon, name, addr, toilets], ...]}
"""
import json, re, sys, datetime
import osmium

NAME = re.compile(r"7[-‐‑–]?\s?(eleven|11)|統一超商", re.I)

OTHER = re.compile(r"familymart|全家|萊爾富|hi-?life|ok\s?mart|美廉社", re.I)

def is_711(t):
    if OTHER.search(t.get("name", "") + " " + t.get("brand", "")):
        return False
    if t.get("brand:wikidata") == "Q259340":
        return True
    return t.get("shop") == "convenience" and bool(NAME.search(t.get("name", "") + " " + t.get("brand", "")))

def info(t):
    name = t.get("name") or "7-ELEVEN"
    br = t.get("branch") or t.get("branch:zh") or ""
    if br and br not in name:
        name += " " + br + ("" if br.endswith("門市") else "門市")
    addr = "".join(x for x in [t.get("addr:city"), t.get("addr:district"), t.get("addr:street"),
                               (t.get("addr:housenumber") + "號") if t.get("addr:housenumber") else ""] if x) or t.get("addr:full", "")
    toilets = t.get("toilets", "")
    return name, addr, toilets if toilets in ("yes", "no") else ""

class H(osmium.SimpleHandler):
    def __init__(self):
        super().__init__()
        self.out = []
    def node(self, n):
        t = dict(n.tags)
        if is_711(t) and n.location.valid():
            self.out.append(["n%d" % n.id, round(n.location.lat, 6), round(n.location.lon, 6), *info(t)])
    def way(self, w):
        t = dict(w.tags)
        if not is_711(t):
            return
        pts = [(nd.lat, nd.lon) for nd in w.nodes if nd.location.valid()]
        if pts:
            self.out.append(["w%d" % w.id, round(sum(p[0] for p in pts) / len(pts), 6),
                             round(sum(p[1] for p in pts) / len(pts), 6), *info(t)])

h = H()
h.apply_file(sys.argv[1], locations=True)
h.out.sort(key=lambda s: s[0])
json.dump({"updated": datetime.date.today().isoformat(), "source": "© OpenStreetMap contributors, ODbL",
           "stores": h.out}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(h.out), "stores")
