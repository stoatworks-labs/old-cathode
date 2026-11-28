#!/usr/bin/env python3
"""
presets/arena.json from source/Presets.h, so Resolume's own preset menu and the
plugin's Preset control cannot disagree.

    tools/arena_presets_table.py           rewrite presets/arena.json
    tools/arena_presets_table.py --check   exit 1 if it is stale (tools/verify.sh)

Each row of Presets.h becomes an Arena preset that sets every control the row
covers AND the plugin's own Preset choice to the row's name. Option controls are
written by option NAME, which comes from presets/arena-schema.json (harvested
from Arena by stoatworks-backend/resolume-presets/arena_presets.py). Arena-only
presets, which the plugin's table does not have, live in presets/arena-extra.json
and are appended as they are.

Arena drops commas from preset names, so the Arena preset's name is the row's
name without them; the Preset value keeps the row's own spelling.

After this, `arena_presets.py build <repo>` turns arena.json into the XML that
CMake compiles in.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DISPLAY = "SW Old Cathode"

# The order of presets::Param, by the names Arena shows. Perspective X/Y and
# Zoom are framing and are not in the table; they are `keep`.
ORDER = ["System", "Source", "Luma Bandwidth", "Chroma Bandwidth", "Saturation", "Tint",
         "Dot Crawl", "Ghosting", "Ghost Delay", "Noise", "Dropouts", "Interference",
         "Vertical Hold", "Jitter", "Tracking", "Head Switch", "Hum", "Interlace",
         "Mask Pattern", "Mask Pitch", "Mask Strength", "Scanlines", "Beam Bloom",
         "Persistence", "Halation", "Brightness", "Contrast", "Curvature",
         "Corner Radius", "Vignette"]
KEEP = ["Perspective X", "Perspective Y", "Zoom"]


def build():
    src = (ROOT / "source/Presets.h").read_text()
    schema = json.loads((ROOT / "presets/arena-schema.json").read_text())[DISPLAY]["params"]
    by_name = {p["name"]: p for p in schema}
    enum = re.search(r"enum Param\s*\{(.*?)\};", src, re.S).group(1)
    names = re.findall(r"\bk[A-Z]\w*", enum)
    if len(names) != len(ORDER) + 1:  # + kParamCount
        sys.exit(f"presets::Param has {len(names) - 1} entries and ORDER {len(ORDER)}: update ORDER")
    presets = []
    for m in re.finditer(r'\{\s*"([^"]+)",\s*\{(.*?)\}\s*\}', src, re.S):
        name, body = m.group(1), m.group(2)
        vals = [float(x.rstrip("f")) for x in re.findall(r"\*/\s*([-0-9.]+f?)", body)]
        if len(vals) != len(ORDER):
            sys.exit(f"{name}: {len(vals)} values, expected {len(ORDER)}")
        params = {}
        for n, v in zip(ORDER, vals):
            p = by_name[n]
            if p["type"] == "choice":
                params[n] = p["options"][int(v)]
            elif p["type"] == "bool":
                params[n] = bool(v)
            else:
                params[n] = v
        params["Preset"] = name
        presets.append({"name": name.replace(",", ""), "params": params})
    table = [p["params"]["Preset"] for p in presets]
    if table != by_name["Preset"]["options"][1:]:
        sys.exit(f"Presets.h rows {table} do not match the Preset choice Arena listed "
                 f"{by_name['Preset']['options'][1:]}: re-harvest the schema")
    presets += json.loads((ROOT / "presets/arena-extra.json").read_text())
    out = {DISPLAY: {"kind": "effect", "uid": "OC01", "keep": KEEP, "presets": presets}}
    return json.dumps(out, indent=2) + "\n"


def main():
    want = build()
    path = ROOT / "presets/arena.json"
    if "--check" in sys.argv[1:]:
        if path.read_text() != want:
            print("presets/arena.json is stale against source/Presets.h: run tools/arena_presets_table.py, "
                  "then arena_presets.py build")
            return 1
        print(f"   presets/arena.json agrees with source/Presets.h")
        return 0
    path.write_text(want)
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
