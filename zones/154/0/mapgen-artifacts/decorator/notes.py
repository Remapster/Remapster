import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('neck-arrow-northeast','neck-arrow-west')]
h.append({"id":"neck-arrow-northeast","for":["reviewer"],"applies_to":{"box":[1244,890,1290,924]},"text":"Remark neck-step-arrows asks for an arrow pointing north at (1261,909). It crosses the ledge at that spot at K 0.4, but leans 25 degrees to the east, along the tunnel: pointing due north, its tip came within about 1 px of the tunnel's west wall, and E-09 wants about 2 px free. For due north, set its transform to rotate(-90 1261 909)."})
h.append({"id":"neck-arrow-west","for":["reviewer"],"applies_to":{"box":[1146,994,1186,1034]},"text":"The arrow at I-8 stands as remark neck-step-arrows asks: at (1165,1006), pointing east, K 0.4."})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Decorator, round r0, map 154/0

A regeneration for one new remark. There were no findings.

## Remark

- **neck-step-arrows**: done. Two small red one-way arrows (E-09), both K 0.4, across the cartographer's new ledges.
  - I-8: at (1165, 1006), pointing east, as asked.
  - J-7: at (1261, 909), pointing north but leaning 25 degrees to the east, along the tunnel. Pointing due north, its tip nearly touched the tunnel's west wall.

## Kept

- **Water**: only the pond, green as on the game map. None at the mouth of the northeast tunnel: the pictures and the game map show none.
- **Exit labels and arrows**: as they were.
- **Landmarks, stairs, holes and pits**: none. The game map draws no landmark, and the slopes have no lines across them.
- **Place names**: the game map prints none in the cave.

## Unsure

- The lean of the J-7 arrow: the remark says north. The handoff has the value for due north.
- The pond: the pictures show a bare bed. The green fill rests on the game map and on the water flag in the data.
- Flowers and low bushes grow by the pond, and a tree on the wall above it. The game map draws none, so they are left out.
''')
