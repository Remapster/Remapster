"""r0: the K-6 ends 5 px wide, one dash; then handoff and report."""
import json, pathlib
O = pathlib.Path(__file__).resolve().parent.parent / "out"
F = O / "drawing.svg"
s = F.read_text(encoding="utf-8")
for a, b in (("1372,725", "1372,724"), ("1468,757", "1468,756")):
    assert s.count(a) == 3, (a, s.count(a))
    s = s.replace(a, b)
F.write_text(s, encoding="utf-8")
H = O / "handoff.json"
h = json.loads(H.read_text(encoding="utf-8"))
e = next(x for x in h if x["id"] == "caves-covered")
e["text"] = ("The three caves at K-3 (1394, 372), K-6 (1362, 724) and K-6 (1458, 756) can be walked into but are no exits here. "
             "They are drawn as covered ways (E-08) with their mouths open to the field. The short line across the far end of each "
             "is on purpose: the ground ends there and the way is closed (gone-exit-k3, gone-exits-k6; E-01). "
             "No exit labels. The game map does not show them.")
H.write_text(json.dumps(h, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
(O / "report.md").write_text("""# North Gustaberg [S], map 88/0: cartographer, round r0

Two remarks, no open findings. The drawing goes on from the map's last run; only the three caves are changed.

## Remarks

- **gone-exit-k3**: done. The cave at K-3 has a line across its end, near (1404, 370), where the ground ends.
- **gone-exits-k6**: done. Both caves at K-6 have a line across their ends, near (1372, 722) and (1468, 754), where the ground ends. One side of each moved by 1 px at the end, so that the line across shows whole.

People can walk into the caves, so they stay, as covered ways. The line across has the same thin, dashed class as their sides, as E-01 and the role guide have it for a covered way. Their mouths stay open.

## Left as it was, on purpose

- Everything else, as approved in the last run: the two new exits, the closed gates at E-7, E-11 and H-11, the ramp at F-9, the south-east edge and the gorge.
- The ways behind the closed gates still fade out, with paler lines: nobody can reach them (F-03). The remarks do not name them.
- The tunnel at the west end of the gorge, C-8, also a gone exit, still ends open, with paler lines: nobody can reach it either.
- What the final checks list (loose ends, slivers, drops, the door at F-7, a small island at J-7) lies outside the three caves and was not changed.

## Unsure

- The caves are only about 5 px wide, so the line across each is a single dash. At full size it reads as a closed end; on the whole map it is small.
- The editors may want the ways behind the closed gates, or the tunnel at C-8, closed as well.
""", encoding="utf-8")
