import json
p='out/handoff.json'; h=json.load(open(p))
T={
'hall-true-shape':"The game map draws the round hall as one plain closed circle. The drawing shows what is there: four ledges at -16 yalms, the bridge from the north-west ledge to the round lift platform, and the open shaft between them as a pit (W-12, wall-te09d0, data-pit). The circle is open where the seven passages come in, on purpose.",
'pit-wall-under-ledges':"The round wall of the shaft runs on under the ledges. It is left out of walls-hidden on purpose: dashes there would lie across the mouths of the seven passages and look like a closed way.",
'hall-lift':"The platform with the bridge is lift @092, the way to map 9/0. It is one plain platform now (E-10). The inner circle of radius 15 px, the edge of the moving part, is taken out on purpose, as the other four lifts have no such line either. A lift mark or a leader of the last run that was fitted to that circle needs another look; E-10 asks for the label Elevator and no more.",
'lift-rooms':"Four squares are lift cages to map 9/3, centres (1056,864), (1184,1056), (992,1184), (864,1056). Their walls are drawn on the shaft, 52 px square like the other rooms and as on the game map, not on the slightly smaller cage with its small recesses. Each has two doorways. By E-10 each is a plain platform with the label Elevator; the last run named them Lift.",
}
for e in h:
    if e['id'] in T: e['text']=T[e['id']]
h.insert(1,{"id":"hall-pit-not-hole","for":["decorator","reviewer"],"applies_to":{"box":[964,964,1084,1084]},
"text":"The shaft is marked as a pit, not as a hole, although walkable.geojson has floor at its foot (-32 yalms). In 3D the foot is closed all round, with no doorway, and the data has a floor nobody sees at -16.8 across the shaft, so it seems nobody can drop in. W-12 names the open shaft round the lift in Pso'Xja as a pit. That foot is therefore not drawn as floor. No red arrow belongs here."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Pso'Xja 9/4, cartographer, round r0 (regeneration)

The ticket asks for the style guide of today. No remarks and no findings to answer.

Changed, all in the round hall:

- Holes and pits (W-12): the open shaft round the lift is now a pit, one closed wall line along the hall wall, the four ledges, the bridge and the platform. Before, its foot at -32 yalms was drawn as lower floor; that floor is taken out.
- Lift (E-10): the platform is plain. The second circle inside it is taken out.

Checked against the guide and left as it was:

- Walls: all built and straight, as all ground here is laid stone (W-01, W-02). Doorways have their true width, 10 px (R-06).
- Floors: laid floor everywhere (F-01). The squares are floor with walls, not rooms (R-02).
- Exits: the map has no exit to another zone. The five lifts are the ways to maps 9/0 and 9/3; no way runs on past the edge, so `context` is empty. The other ways to 9/3 in the brief lie 12 to 16 yalms higher or are doors of that map.
- Labels are the decorator's. The handoff says what E-10 asks for at the lifts.

Left out on purpose: the shaft's wall under the ledges, the short strokes at the pillars, the bare wedges behind the hall wall, the shaft bottoms under the four lift cages.

`svgq.py finish`: all four checks clear.

Unsure:

- Pit or hole. The data has floor at the foot of the shaft, but no doorway leads out of it, and a floor nobody sees at -16.8 yalms seems to stop a fall. If players can drop in and walk there, change `data-pit` to `data-hole` on wall-te09d0.
- Whether both doorways of each lift room are open at this level at the same time. Both are drawn open.
""")
