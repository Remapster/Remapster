import json
p='out/handoff.json'; d=json.load(open(p))
new=[
 ("ledge-rubble-e8",["decorator","reviewer"],[660,1062,684,1100],"rubble-ledges: ledge-46 runs right across the corridor at y 1083, on purpose. Rubble rises slowly from the north and drops 1.5 yalms to the south; it was tried in the game, people get over it one way only. It needs a small red one-way arrow (E-09) pointing south, crossing at (672, 1083). Draw no stones."),
 ("ledge-rubble-h7",["decorator","reviewer"],[955,850,1000,880],"rubble-ledges: ledge-47 runs right across the corridor at x 979, on purpose, and meets the corner of the south wall. High side in the west. It needs a small red one-way arrow (E-09) pointing east, crossing at (979, 864). Draw no stones."),
 ("ledge-rubble-h6",["decorator","reviewer"],[1018,722,1064,752],"rubble-ledges: ledge-48 runs right across the corridor at x 1043, on purpose, and meets the corner of the south wall. High side in the west. It needs a small red one-way arrow (E-09) pointing east, crossing at (1043, 736). Draw no stones."),
 ("broken-stairs",["editor","reviewer","decorator"],[1334,824,1376,1160],"Question for the editor: can people get up the broken stairs in the two eastern stair rooms, at (1350, 832) and (1350, 1152)? A step is broken out there, with rubble in the gap. The next step up is about 1.5 yalms high in the south and middle, but only about 0.9 on the north side, which is within the climb. stops.geojson has it as a drop to the west with no way back. No ledge is drawn, as it would say that nobody gets from this map up to the exits to Cloister of Frost and Qu'Bia Arena behind them. If people can only come down, each needs a ledge at x 1350 from wall to wall and an arrow to the west."),
]
ids={n[0] for n in new}
d=[e for e in d if e['id'] not in ids]
d+=[{"applies_to":{"box":b},"for":f,"id":i,"text":t} for i,f,b,t in new]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
