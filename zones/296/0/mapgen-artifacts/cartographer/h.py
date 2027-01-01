import json
def e(i,f,t,b,**k): return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
H=[
e('west-road-closed',['decorator','reviewer'],'The exit to Windurst Waters is gone. An unseen wall stops people both ways at about (400,813) to (411,843), and the road ends there with a wall. No floor, name or arrow belongs behind it.',[260,780,470,860]),
e('south-road-closed',['decorator','reviewer'],'The exit to Windurst Woods is gone. An unseen wall stops people both ways at (1329,1775) to (1353,1766), and the road ends there with a wall. No floor, name or arrow belongs behind it.',[1260,1680,1370,1890]),
e('residential-closed',['decorator','reviewer'],'The exit to the Residential Area is gone. An unseen wall fills the archway at x 284, so the facade is one closed wall at x 283. Only the steps in front of the arch, about x 304 to 314, y 1652 to 1676, are still in use; the stairs inside the arch, the blue name and its arrow go.',[180,1580,320,1770]),
e('canal-gate-shut',['decorator','reviewer','editor'],'The exit to Toraimarai Canal is gone. A shut stone gate fills the mouth of the way under the hill in the 3D view, so the wall runs across the mouth and the covered way behind it is left out, with the stairs inside, the name and the arrow. The data has no door there and still has floor behind the gate. Not tried in the game: if the gate opens in Dynamis, the covered way comes back.',[945,380,1050,500]),
e('manor-rooms',['decorator','reviewer'],'Places 1 to 6 of the table of differences are walls, steps and floor inside the five manors. The original draws no rooms there, only the plain floor for the building, and the terraces and outer walls still stand in the 3D view. Nothing to change in the drawing.',[610,350,1470,950]),
e('tower-door',['reviewer','editor'],'Left as in the original: the way into Heavens Tower is open to y 808. The data has an unseen wall across it at y 838, inside the arch, but the table of differences does not name it, and I cannot tell from these files whether the original has it too. The exit to Windurst Walls, set by hand at (1031,854), lies in front of it. Should the floor end at y 838?',[1000,800,1050,880]),
e('manor-drops',['reviewer'],'measure.py drops lists many drops with no line. The tallest beside walked floor, up to 5.4 yalm, are nearly all the terrace walls of the manors, which the original leaves without a line as well. They stay as they were approved.',[610,330,1470,960]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Dynamis - Windurst [D] (296/0), cartographer, r0

This map is an alternate of Windurst Walls (239/0). Only the closed ways changed; the rest of the drawing is the approved one.

## Changed
- **C-7, road to Windurst Waters**: ends with a wall (`wall-22`) where the data has an unseen wall. The floor behind is gone.
- **K-14, road to Windurst Woods**: ends with a wall (`wall-23`) at the unseen wall, about 45 px north of the old exit.
- **B-13, Residential Area**: the archway is closed by one straight wall (`wall-tbc5ee`, which took in `wall-16`). The way behind is gone.
- **H-4, Toraimarai Canal**: a shut stone gate stands in the mouth of the way, at H-3. A wall (`wall-24`) runs across it, and the covered way behind is gone, with its group `canal-passage`.

## Left as it was
- Places 1 to 6 of the table (E-7, K-6, K-7, G-3, E-5, K-5): what is gone lies inside the manors, where the drawing shows no rooms.
- Drops with no line: `svgq finish` lists 557 beside walked floor. I looked at the tallest, up to 5.4 yalm. They are nearly all terrace walls of the manors, which the original leaves without a line too. I did not go through the rest one by one.

## Unsure
- The canal gate looks shut in the 3D view, but the data names no door there. Nobody has tried it in the game.
- Heavens Tower (H-7): the data has an unseen wall 5 yalm inside the door, at y 838. The drawing keeps the original's open way.

There were no findings and no remarks to answer.
''')
