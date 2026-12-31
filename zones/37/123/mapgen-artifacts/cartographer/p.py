s=open('scratch/draw.py').read()
s=s.replace("(669,797),(669,861),(655,875)]","(669,797),(669,862),(655,862)]")
s=s.replace("    add(a,f(pl+rim[1:-1])","""    for sp in ([(836,1417),(856,1428)],[(843,1480),(863,1469)],[(896,1517),(896,1494)],[(949,1480),(929,1469)],[(956,1417),(936,1428)]): add(a,f(sp))
    add(a,f(pl+rim[1:-1])""")
open('scratch/draw.py','w').write(s)
import json
H=[
("no-exits",None,"This map has no exit or passage that people walk through, so no wall opens to the outside and nothing is in context. svgq reach has no exit to start from and calls the whole floor an island: that is expected.",[500,500,1548,1296],True),
("blind-doors",["decorator","reviewer"],"The four corridor ends in the north and south corridors' side niches have door leaves with nothing behind them, neither door nor exit in the data. The two north ends (896,530) and (1152,530) are closed with a wall. The niches, about 8 px (1.3 yalm) deep, are left out along with the small bumps of the outer walls, so the walls run straight (W-07). Traced lines differ there on purpose.",[514,526,1534,1296],False),
("gates",["editor","decorator","reviewer"],"All gates between the halls stand as open arches in the 3D view and are drawn open. The game may close some of them during the event; the data here does not say. Gates at (640,790), (896,790), (768,656), (1024,656), (714,877), (662,912), (764,912) and their mirror images, and (1152,1296). Should any be marked? The door _11n at (896,1296) is shut in the 3D view, is a door in the data, and is drawn open to its width.",[614,630,1434,1306],False),
("windows",["decorator","reviewer"],"The small rooms at height 6 look out over the west and east halls (height 0) through windows at (678,835), (678,989), (1370,835), (1370,989). The sill is about 1 yalm high and more than people can walk up, so the wall is closed there, although walkable.geojson runs through. No way down, no arrow.",[660,797,768,1027],False),
("balconies",["decorator","reviewer"],"The two balconies are at height 6 over halls at 0. An unseen wall follows their rim, so nobody drops off: no red arrow. The dashed line is the foot of the wall under the overhang.",[584,856,664,968],False),
("ledges-no-arrow",["decorator","reviewer"],"Unseen walls stand along the ledges of the four corner halls (0 to -2), so people take the short slopes between the ledge ends. The ramps in the four ramp halls rise from 0 to 6; their lower ends are open on purpose. Ledges are open-ended there. No arrows: a ramp in the same hall leads back up (E-09). I saw slopes only, no stairs.",[522,538,1526,1286],False),
("chamber-west",["editor","decorator","reviewer"],"Shaft chamber. The platform in the middle and the way to it are floor in the data only (height 1 to 2.7), nothing is drawn there in the 3D view but a ring and two rails; I take it for a lift or carrier the game adds, and _j1d at its middle for its trigger. Drawn as platform and bridge on floor-L1. The shaft round it is dark, with only a flat catching plane at -4 in the data, so it is a pit. Is it a lift, and does it need the label Elevator (E-10)?",[822,1388,970,1517],True),
("chamber-east",["editor","decorator","reviewer"],"Same shape as the west chamber, same drawing (T-07); catching plane at -20. People arrive here from map 37/127 and the data says arriving only. There is no walked way out of the chamber to that map, so there is no opening. An arrival needs no brown arrow (E-09).",[1078,1388,1226,1517],True),
("chamber-pillars",["reviewer","decorator"],"The five short lines in each shaft chamber are the pillars between the outer wall and the shaft, 3 to 4 yalms high. They cut the sloping rim into pieces; only the two beside the corridor join it on foot. The other pieces are floor, not raised ground, so they stay floor with full lines; the marker map_to_a (1137,1500) stands on one of them.",[822,1388,1226,1517],True),
("hall-pillars",["decorator"],"Leaning pillars stand in two rows in the middle hall, at about y 880 and y 944. Their feet are too small for walls and are left out. Look with mg view at 960,980, yaw 0, height 9 if you want them as decoration.",[770,870,1278,950],False)]
out=[]
for i,fo,t,b,m in H:
    e={"id":i,"text":t,"applies_to":{"box":b}}
    if fo:e["for"]=fo
    if m:e["meant"]=True
    out.append(e)
json.dump(out,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Temenos, map 37/123, round r0

No feedback and no findings to answer. First drawing of this map; there is no game map to compare with.

## Drawn
- Four corner halls, four ramp halls, the west and east halls with their balconies, the small rooms, the middle hall and two shaft chambers. All walls are built. The map is the same left and right, and its halls the same north and south, and it is drawn so.
- Ledges at the 2 yalm drops of the corner halls, along both sides of the four ramps and round the two balconies.
- In each shaft chamber: the outer wall, the dark shaft as a pit, the platform with the way to it on the upper level, and the five pillars as short lines.

## Left out or moved on purpose
- Side niches with blind doors and small bumps of the outer walls (W-07).
- The windows between the small rooms and the west and east halls are closed: the sill is about 1 yalm high.
- The flat catching planes at -4 and -20 in the shafts, and the feet of the pillars in the middle hall.
- The loose traced lines in the shafts and at the door frames.

## Unsure
- Whether the platforms in the shaft chambers are lifts. Only the data has floor there.
- Which gates the game closes during the event. All are drawn open.
- Whether the pieces of the sloping rim behind the pillars should be paler: only a marker in the east chamber says that people stand there.
""")
