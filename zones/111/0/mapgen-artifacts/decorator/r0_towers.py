"""glacier-tower-stencil: stencils for the six towers, the old rooms' decor out, new arrow tails."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEET = {"northwest": (752, 930), "north": (1106, 931), "middle": (1008, 1087),
        "southwest": (880, 1219), "east": (1232, 1055), "south": (1072, 1309)}
ARROWS = {"z33i": (18, 58), "z33c": (23, 107), "z33g": (25, 228),
          "z33e": (23, 139), "z338": (20, 219), "z33a": (25, 57)}

p = ROOT / "out/decor.svg"
s = p.read_text(encoding="utf-8")
s = re.sub(r'<path id="(?:stair|buttress)\.[^>]*/>\n', "", s)
for n, (x, y) in FEET.items():
    use = (f'<use id="tower.{n}" data-layer="landmarks" href="#rm-tower-beaucedine" '
           f'x="{x - 16.3:.1f}" y="{y - 36}" width="33" height="38"/>\n')
    s, k = re.subn(rf'(<g id="tower-{n}"[^>]*>\n)(?:<use[^>]*/>\n)?', lambda m: m.group(1) + use, s)
    assert k == 1, n
p.write_text(s, encoding="utf-8")

p = ROOT / "out/labels.json"
d = json.loads(p.read_text(encoding="utf-8"))
for l in d["labels"]:
    k = l["id"].split(":")[-1]
    if k in ARROWS:
        l["arrow"]["gap"], l["arrow"]["length"] = ARROWS[k]
p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
