#!/usr/bin/env python3
"""Merge the per-batch tag files into metadata.js (for the portal) and metadata.json."""
import json, glob, os, sys

reps = json.load(open("reps.json"))
frames = json.load(open("frames.json"))

# copies per slug (how many Figma frames share this exact visual)
copies = {}
name_aliases = {}
for fr in frames:
    slug = os.path.splitext(os.path.basename(fr["file"]))[0]
    copies[slug] = copies.get(slug, 0) + 1
    name_aliases.setdefault(slug, set()).add(fr["name"])

# gather metadata from batches, index by slug
meta = {}
for f in sorted(glob.glob("batch_*_out.json")):
    try:
        for item in json.load(open(f)):
            meta[item["slug"]] = item
    except Exception as e:
        print(f"! {f}: {e}", file=sys.stderr)

images, missing = [], []
for r in reps:
    slug = r["slug"]
    m = meta.get(slug)
    if not m:
        missing.append(slug)
        m = {"title": r["name"], "description": "", "category": "uncategorised",
             "mood": "", "tags": [], "palette": []}
    images.append({
        "name": r["name"],
        "file": r["file"],
        "title": m.get("title") or r["name"],
        "description": m.get("description", ""),
        "category": m.get("category", "uncategorised"),
        "mood": m.get("mood", ""),
        "tags": m.get("tags", []),
        "palette": m.get("palette", []),
        "copies": copies.get(slug, 1),
        "aliases": sorted(name_aliases.get(slug, [])),
    })

payload = {"images": images}
with open("metadata.json", "w") as f:
    json.dump(payload, f, indent=1)
with open("metadata.js", "w") as f:
    f.write("window.GALLERY = " + json.dumps(payload) + ";\n")

print(f"images written: {len(images)}")
print(f"total frames represented: {sum(i['copies'] for i in images)}")
if missing:
    print(f"MISSING metadata for {len(missing)}: {missing}")
