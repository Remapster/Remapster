import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='no-drop-arrows']
h[0]['text']="The decor and the labels are empty on purpose. The game map prints no name but the title and draws no landmark, water or symbol; the brief lists no exit and no water. The passages lead to other maps of the zone and get no label (E-04). The lift shaft at J-6 to K-8 has no lift, name or arrow, as the remark lift-shaft-pit asks."
h.append({"id":"no-drop-arrows","for":["reviewer"],"text":"No red arrow is drawn for the drops in stops.geojson, at the halls at I-7 and I-9. Their upper sides lie 7 to 26 yalm over the hall floors: they are ceilings, wall tops and ornaments, which the brief lists as not floor (E-09)."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator's report, 275/13, r0 (regeneration ticket)

No remarks and no findings were open for the decorator. `decor.svg` and `labels.json` are unchanged, and both are empty on purpose.

- **New in the floorplan:** the lift shaft as a brown pit at J-6 to K-8 (remark lift-shaft-pit) and the two piers in the hall at I-9 (remark wall-blocks-in-halls). Neither needs decor. The shaft gets no lift, name or arrow, as its remark asks. This replaces what the last report said about the east corridor as a passage to 275/0.
- **Labels: none.** The game map prints only the title. The brief lists no exits, only passages to other maps of the zone, and those get no label (E-04).
- **Water, landmarks: none.** The game map and the brief have none.
- **Stairs: none.** The sloping corridors are smooth ramps (F-08). Measured again on two of them, at I-7 to J-7 and at F-8 to G-8: 10 yalm each, with no step.
- **Red arrows: none.** The drops in `stops.geojson` start from ceilings and wall tops, not from floor people walk on.
- Looked at: the preview of the whole floorplan beside the game map, the texture map, and four 3D views.

## Unsure

- The dark red cross in the floor of the hall at I-7 is left out, because the game map does not draw it and an outline on level floor could be read as a pit. If other maps of the zone draw such a cross, this one should too; only this map is in the folder.
""")
