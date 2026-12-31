import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is right and easy to read: the large terrace with its fountain, the round platform, the east terrace and the walkways lie on the stone of the data, every way is open and the rim is closed as it should be. One blemish: three free patches of soil are drawn as paving."
d['coverage']['H-11']="East half of the fountain and the walkway mouth, open. The south tip of the soil patch of H-10 ends here."
d['new']=[{"role":"cartographer","cell":"H-10/c4","box":[1014,1300,1056,1359],"ids":["floor-2","floor-3"],"severity":"low","category":"design",
"title":"Three free patches of soil have the colour of paving",
"text":"The texture map shows bare soil inside the paving at three places: about (1014-1056, 1300-1359) under tree-east, about (893-924, 1246-1281) under tree-north, and about (1399-1433, 1415-1447) near tree-east-terrace. It is the same soil as at the broken rims, which has the natural colour in floor-4 to floor-7, but here floor-2 and floor-3 run over it as laid floor. The floor colour follows the ground (F-01), and as it is the trees seem to grow out of the paving. Right: one simple shape of rm-f-floor_field on each patch, along the soil's edge in the texture (--filter dark shows it), with no line round it, as people walk over it. Also in: G-10, H-11, K-11."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 182/103

One finding, low: three free patches of soil are drawn as paving (H-10, G-10, K-11).

## Routes

The map has no exit way and no named place; the only way in or out is the conflux at (1456, 1352), so the walk starts there.

- Conflux to the large terrace: K-11, J-11, I-11, H-11. Open, with stairs on the way; nothing raised.
- Conflux to the north-east stairway: K-11, K-10. It ends at a wall. The 3D view shows the steps break off in the air: cleared up.
- Large terrace to the round platform: G-10, G-9, G-8, G-7. Open, with stairs on the way; nothing raised.
- Large terrace to the west stairway: G-11, F-11, E-11. It ends at a wall. The 3D view shows the steps break off in the air: cleared up.
- Large terrace to the south-west round: G-11, F-11, F-12, F-13. Open; nothing raised.
- Large terrace to the south bay: G-11, G-12. A dead end; the 3D view shows a parapet on its three sides: cleared up.
- Round the fountain: G-10, H-10, H-11, G-11. It reads as a basin with water; nothing raised.

## Checks

- reach lists the whole floor as an island. The handoff closed-rim says why, and it is right: the exit is a conflux on the open floor.
- drops lists 17 spots beside walked floor. They are the feet of the spikes on the round platform's rim, outside the wall, and parts of the fountain. None needs a line.
- decor-check lists the fountain's rim and arms on wall-1. The stone lies so in the texture map.
- The two drops of stops.geojson lie far under the terraces, and its unseen walls run along the drawn natural edges.

## Unsure

- There is no game map, so nothing says which landmarks the game would show, such as the spikes round the platform. They are in the data.
- The conflux was set by hand and is not exact. It lies on floor, but the pictures do not show where it really stands.
- The trees at F-12 and G-10 stand up to about 30 px off their trunks to keep clear of the wall. I took that as fine.
""")
