import json
dr=["decorator","reviewer"]
H=[]
def a(i,t,box=None,f=dr,**k):
    e={"id":i,"for":f,"text":t}
    if box: e["applies_to"]={"box":box}
    e.update(k); H.append(e)
a("whole-map-one-floor","The battlefield has no exits, so reach calls the whole floor an island. The floor is closed on purpose.",[735,735,1313,1342],["reviewer"],meant=True)
for s,b in(("west",[832,1340,960,1404]),("east",[1088,1340,1216,1404])):
    a("apse-drop-"+s,"The round south end lies about 4.5 yalms under the hall and its half-round balcony. The game map shows no line here; the drop is real in the height data, so it has a ledge (W-05). I found no stairs. Nothing shows whether people can jump down, so the walls keep full strength (no data-unreached) and no way down is claimed.",b,meant=True)
a("narrow-doorways","The game map draws the ways between rooms and corridors as wide as the corridor. The drawing has the short, narrow doorways of the data (floor about 4 yalms wide, door boxes 5), as the dungeon page's R-06 asks. The openings are drawn 8 px between the wall lines.")
for i,b,t in(("stairs-centre-north",[1012,950,1036,970],"rises to the south, 0 to 4 yalms"),
  ("stairs-west",[886,1076,906,1100],"rises to the east, 0 to 4 yalms"),
  ("stairs-east",[1142,1076,1162,1100],"rises to the west, 0 to 4 yalms"),
  ("stairs-south-west",[756,1206,780,1226],"goes down to the south, 0 to -4 yalms"),
  ("stairs-south-east",[1268,1206,1292,1226],"goes down to the south, 0 to -4 yalms")):
    a(i,"Flight of stairs in the corridor: "+t+". The drawing has plain floor. The treads are about 12 px wide, in the middle of the corridor.",b,["decorator"])
a("columns-left-out","No walls for: the small loops at the hall centres, in the rooms at (832,1088) and (1216,1088), and beside the balconies (columns in the data, not on the game map); the four low rounded plinths with columns in each large hall; the teleporter platforms, up to 1 yalm high. The drops report names platform posts and column feet; they need no ledge (W-05).")
a("outside-terrace","The floor ends in the row of pillars, as on the game map. The terrace, rocks and discs south of it are scenery and are not drawn.",[776,1364,1272,1588])
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Report, map 76/2 (Silver Sea Remnants), round r0

There were no remarks and no findings.

## Drawn
- The whole floor and its walls on one level, from the texture and height maps: four large halls, the square rooms and the corridors between them. The ground is laid stone, so all lines are straight built walls. East is the mirror of west, as in the data.
- I drew the lines new on whole px rather than copying the traced ones, so they have new ids. By `svgq diff --traced`, 94 % of the drawn wall length lies within 3 px of a traced line and all of it within 8 px.
- Doorways have the narrow width of the data; the game map draws them as wide as the corridors.
- A ledge where the south halls drop about 4.5 yalms to their round south ends. The game map has no line there.

## Left out on purpose
- The terrace, rocks and discs outside the pillars; nobody walks there.
- Small alcoves in the room walls, column feet, low plinths and teleporter platforms.
- The columns at the hall centres, in two rooms and beside the balconies: they are in the data, but not on the game map.

## Unsure
- Whether people can get down to the round south ends, and back. If they cannot, those walls should be at half strength (F-03); if the drop is one-way, it needs the arrow (E-09).
- Whether the left-out columns stand there in play.
- The rooms and halls have no names in the brief; the names of the area groups are my own, by position.

## Checks
Lint and doors are fine (10 of 10 doors open). Reach reports the closed floor and the two round ends as islands, since the map has no exits; the handoff explains them. The drops still listed inside the rooms and halls are posts and column feet.
""")
