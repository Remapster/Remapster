import json
H=[{"id":"stairs-read-as-steps","for":["reviewer"],"text":"The lines on the chamber's platform and at the east end of its footbridge are stairs seen in the 3D view and the height map. The steps are low (about 0.4 yalm). Lines between two real step edges stand on the bands of the paving, to keep the usual spacing. The bends follow the real edges.","applies_to":{"box":[912,973,1154,1075]}},
{"id":"ponds-look-dry","for":["reviewer"],"text":"Both ponds follow the closed lines of the drawing and the water of the data (W-12). The pictures show a dry, dark hollow there.","applies_to":{"box":[952,893,1153,1155]}},
{"id":"elevator-name","for":["reviewer"],"text":"The lift has no zone line, so its label is written by hand from the brief: Elevator, with Ra'Kaznar Inner Court (E-10, N-02). That this platform is the way there is a conclusion from its mesh name and place. It has no exit arrow.","applies_to":{"box":[449,952,566,1096]}},
{"id":"way-to-audience-chamber","for":["cartographer","reviewer"],"text":"Still open, from the cartographer: the 3D view shows a door shape in the wall at the west end of the chamber. Neither the data nor the brief says that it leads to Audience Chamber (277/102), so it has no name and no opening. If an editor confirms the way, the wall needs an opening.","applies_to":{"box":[884,986,922,1062]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, 277/0 Ra'Kaznar Turris, r0

There were no remarks and no findings. This map has no game map, so shapes come from the texture map, the height map and the 3D view.

## Drawn
- Two ponds beside the chamber's platform and footbridge.
- Stairs: the steps on the east half of the platform, the flight at its west end, and three steps at the east end of the footbridge.
- One label: Elevator / Ra'Kaznar / Inner Court, on the platform in the west.

The ring and the middle way are ramps, so they stay plain. There are no arrows: the data has no drops here. The files give no names for the hall, the ring or the chamber, so they have none.

## Unsure
- Whether the ponds are water: the data says so, the pictures show a dry hollow.
- Whether the platform in the west is the lift to Ra'Kaznar Inner Court. Its mesh name and its place say so; the data has no zone line there.
- Whether people go through the carved wall at the west end of the chamber to Audience Chamber (277/102). It is closed and has no name.
""")
