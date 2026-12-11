#!/usr/bin/env python3
"""Build an offline aggregate region map; never emit respondent coordinates."""
import argparse
from collections import Counter
from html import escape
import json
import math
from pathlib import Path
from analyze_export import NORMAL, TRUE, read_export, require

def features(path, code_key):
    data = json.loads(path.read_text(encoding="utf-8"))
    require(data.get("type") == "FeatureCollection", "Use WGS84 GeoJSON with Polygon or MultiPolygon regions")
    out = {}
    for f in data["features"]:
        code = str(f["properties"][code_key])
        g = f["geometry"]
        require(code and code not in out and g["type"] in {"Polygon", "MultiPolygon"},
                "Missing/duplicate region code or unsupported geometry")
        ps = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        require(ps and all(p and all(len(r) >= 4 for r in p) for p in ps), "Missing polygon rings")
        for poly in ps:
            for ring in poly:
                require(ring[0][:2] == ring[-1][:2] and all(len(a) >= 2 and
                        -180 <= a[0] <= 180 and -90 <= a[1] <= 90 for a in ring),
                        "Polygons must be closed and use longitude/latitude degrees")
        out[code] = ps
    require(out, "No regions found")
    return out

def in_ring(x, y, ring):
    hit = False
    prev = ring[-1]
    for curr in ring:
        a, b = prev[:2]
        c, d = curr[:2]
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
        prev = curr
    return hit

def rollup(path, regions, args):
    out, seen = Counter(), set()
    required = {"ResponseId", "Status", "Finished", args.longitude, args.latitude}
    bounds = []
    for code, polys in regions.items():
        for polygon in polys:
            xs, ys = zip(*[tuple(a[:2]) for a in polygon[0]])
            bounds.append((code,polygon,min(xs),max(xs),min(ys),max(ys)))
    for h, row in read_export(path, args.header_rows):
        require(required <= set(h), "Missing completion, response ID, or location columns")
        if row["Status"].lower() not in NORMAL or row["Finished"].lower() not in TRUE:
            continue
        key = row["ResponseId"]
        require(key and key not in seen, "Blank or duplicate ResponseId in finished responses")
        seen.add(key)
        try:
            x, y = float(row[args.longitude]), float(row[args.latitude])
        except ValueError:
            continue
        if not (-180 <= x <= 180 and -90 <= y <= 90):
            continue
        hits = {code for code, poly, x0, x1, y0, y1 in bounds if
                x0 <= x <= x1 and y0 <= y <= y1 and in_ring(x,y,poly[0])
                and not any(in_ring(x,y,hole) for hole in poly[1:])}
        if len(hits) == 1:
            out[hits.pop()] += 1
    return out

def render(regions, counts, minimum, title, source):
    require(type(minimum) is int and minimum >= 5, "Map minimum cell must be at least five")
    require(set(counts) <= set(regions) and all(type(v) is int and v >= 0 for v in counts.values()),
            "Region counts must be integers and match the boundary codes")
    released = {k:v for k,v in counts.items() if v >= minimum}
    points = [a for ps in regions.values() for p in ps for r in p for a in r]
    xmin,xmax = min(a[0] for a in points),max(a[0] for a in points)
    ymin,ymax = min(a[1] for a in points),max(a[1] for a in points)
    require(xmax>xmin and ymax>ymin and xmax-xmin<=180, "Use boundaries for a single map that does not cross the antimeridian")
    xscale = math.cos(math.radians((ymin+ymax)/2))
    scale=min(690/((xmax-xmin)*xscale),360/(ymax-ymin))
    def xy(a):
        return f"{45+(a[0]-xmin)*scale*xscale:.2f},{70+(ymax-a[1])*scale:.2f}"
    bins = ["#d8e5ea", "#9fc1cc", "#6697aa", "#356c83", "#17445d"]
    hi = max(released.values(),default=1)
    summary = "; ".join(f"{k}: {v}" for k,v in sorted(released.items())) or "No regions above the disclosure threshold"
    lines=['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="510" viewBox="0 0 800 510" role="img" aria-labelledby="heading description">',
           '<rect width="800" height="510" fill="#ffffff"/>',
           f'<title id="heading">{escape(title)}</title><desc id="description">{escape(summary)}. Gray regions are blank or withheld; not necessarily zero.</desc>',
           f'<text x="36" y="36" fill="#152932" font-size="22" font-family="sans-serif">{escape(title)}</text>']
    for code, polys in regions.items():
        v=released.get(code)
        path=" ".join("M"+" L".join(xy(a) for a in r)+" Z" for p in polys for r in p)
        label=f"{code}: {v}" if v is not None else f"{code}: no released value"
        color=bins[min(4,(v-1)*5//hi)] if v is not None else "#eeeeee"
        lines += [f'<path d="{path}" fill="{color}" fill-rule="evenodd" stroke="#576168" stroke-width="0.8"><title>{escape(label)}</title></path>']
    lines += [f'<text x="36" y="463" fill="#152932" font-size="13" font-family="sans-serif">Gray: blank or withheld; not necessarily zero. Minimum count: {minimum}.</text>',
              f'<text x="36" y="485" fill="#364a54" font-size="12" font-family="sans-serif">{escape(source)}</text>', '</svg>']
    return "\n".join(lines)+"\n", released

def main():
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--counts",type=Path,help="JSON object mapping broad region codes to aggregate counts")
    mode.add_argument("--authorized-export",type=Path,help="Private approved export; locations are never written to the output")
    p.add_argument("--boundaries",type=Path,required=True)
    p.add_argument("--code-key",default="STUSAB")
    p.add_argument("--latitude",default="LocationLatitude")
    p.add_argument("--longitude",default="LocationLongitude")
    p.add_argument("--header-rows",type=int,choices=(1,3),default=3)
    p.add_argument("--minimum-cell",type=int,default=5)
    p.add_argument("--title",default="Geographic reach of survey responses")
    p.add_argument("--source-note",required=True,help="State exact geography source, approximate/self-reported and eligible base")
    p.add_argument("--out-dir",type=Path,required=True)
    a=p.parse_args()
    try:
        g=features(a.boundaries,a.code_key)
        c=json.loads(a.counts.read_text(encoding="utf-8")) if a.counts else rollup(a.authorized_export,g,a)
        svg,released=render(g,c,a.minimum_cell,a.title,a.source_note)
        a.out_dir.mkdir(parents=True,exist_ok=True)
        (a.out_dir/"region-map.svg").write_text(svg,encoding="utf-8")
        (a.out_dir/"released-region-counts.json").write_text(json.dumps(released,sort_keys=True,indent=2)+"\n",encoding="utf-8")
        lines=[a.source_note,"Only regions at or above the threshold appear; other regions are unknown or withheld, not automatically zero.","","Region | Released count","--- | ---:"]
        lines += [f"{k} | {v}" for k,v in sorted(released.items())]
        (a.out_dir/"region-map-table.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    except (OSError,ValueError,TypeError,KeyError) as exc:
        p.error(str(exc))

if __name__=="__main__":
    main()
