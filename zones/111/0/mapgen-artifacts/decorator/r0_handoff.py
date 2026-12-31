"""Bring out/handoff.json up to date for this run."""
import json
from pathlib import Path
p = Path(__file__).resolve().parent.parent / "out/handoff.json"
h = [e for e in json.loads(p.read_text(encoding="utf-8")) if e["id"] not in ("tower-stairs-width", "tower-stencils", "psoxja-signs")]
for e in h:
    if e["id"] == "psoxja-arrows":
        e["text"] = ("Remark psoxja-one-arrow: each of the six Pso'Xja exits has one straight arrow from its tower to its label and no leader. "
            "The arrows cross walls and terraces on purpose, and this goes before E-05, N-11 and the earlier finding F001. No head lies on a line. "
            "Gaps and lengths are those of the remark glacier-tower-stencil: the tails start at the edge of the new towers, the heads stay where they were. "
            "The east tower's label stands in the south-east: the nearer free ground north-east of the tower is too narrow to keep 3 px from the walls.")
h += [
 {"id": "tower-stencils", "for": ["reviewer"], "applies_to": {"box": [730, 880, 1255, 1330]},
  "text": "Remark glacier-tower-stencil: the six towers are the stencil tower-beaucedine, at the places the remark gives, and the stair lines and buttresses are out. "
          "Free distance to the nearest wall or ledge, edge to edge: southwest 2.8 px, all others 5.7 px or more. The remark asks for about 3 px, so the southwest tower stays where the remark puts it."},
 {"id": "psoxja-signs", "for": ["reviewer"], "applies_to": {"box": [520, 685, 1380, 1470]},
  "text": "The ticket says this map gets entrance signs (E-12: six ways into Pso'Xja). The decorator's preview shows no sign and no box, with the six arrows or, in a test, without them. "
          "E-12 says to draw no arrow at such exits and to leave their labels; the remarks psoxja-one-arrow and glacier-tower-stencil ask for arrows, and they rank higher, so the arrows stay in labels.json. "
          "Please look at the finished map: if the signs are drawn, the names and arrows of these six should not show beside them, and no sign should cover a tower. "
          "If both show, or no sign does, an editor has to say which holds."},
]
p.write_text(json.dumps(h, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
