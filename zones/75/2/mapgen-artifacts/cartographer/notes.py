import json
W=lambda b:[2048-b[2],b[1],2048-b[0],b[3]]
H=[]
def h(i,f,t,box=None,meant=False):
    e={"id":i,"for":f,"text":t}
    if box:e["applies_to"]={"box":box}
    if meant:e["meant"]=True
    H.append(e)
dr=["decorator","reviewer"];rv=["reviewer"]
h("no-exits",rv,"The map has no exits and no ways to other maps: people come and go by teleporter. The closed outline and the one large island that reach reports are no mistake.",[734,836,1314,1442],True)
st="The floor at the windows lies about 4.5 yalms below the hall and its round balcony, with no stairs or ramp. The ledge is drawn along the edge of the hall. The game map draws hall and terrace as one floor, without it. That nobody gets down there is likely, not proven, so the walls round it are not marked as unreached."
b=[832,771,960,838]
h("west-terrace",dr,st,b,True);h("east-terrace",dr,st,W(b),True)
for i,b,t in [("stairs-west",[756,936,780,984],"up to the south"),("stairs-ring-west",[872,1076,920,1100],"up to the east"),
  ("stairs-ring-east",[1128,1076,1176,1100],"up to the west"),("stairs-east",[1268,936,1292,984],"up to the south"),("stairs-south",[1012,1196,1036,1236],"up to the north")]:
    h(i,["decorator"],"A flight of stairs about 4 yalms high lies in the middle of this corridor, "+t+". Plain floor is drawn there.",b)
h("narrow-doorways",dr,"Every doorway has its true width of 5 yalms (8 px), also the arches without a door, as at (800, 896) and (768, 928). The game map draws them as wide as the corridors (R-06).",[734,836,1314,1442])
h("one-wall-at-doorways",rv,"Between a chamber and a corridor the data has two wall faces about 4 to 5 px apart. One line stands for both, on the face of the chamber, so the corridor runs on to it and the opening lies about 3 px from the middle of the door. That is why svgq.py doors says 'no line' at eight doors: each has its opening, 8 px wide. The blind niches in the chamber walls, up to 2 px deep, are left out.",[734,990,1314,1442])
h("posts-left-out",dr,"Pillars, pillar feet, the raised floor ornaments of the four halls, the small marks in the chambers at (832, 1088) and (1216, 1088) and the posts of the teleporters have no line. They cause the short drops of 1 to 1.6 yalms the drops report still lists.",[734,771,1314,1442])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Map 75/2, round r0

There were no remarks and no findings.

## Drawn
- One floor on level 0: four halls, fifteen chambers and the corridors between them. The east half mirrors the west half.
- Every wall is a built wall, since the floor is laid stone everywhere.
- The ten doors and the arches between corridors are openings 5 yalms wide. The game map draws them as wide as the corridors.
- A ledge stands where the two north halls end above the window terraces, a drop of about 4.5 yalms. The game map does not show it.

## Moved or left out on purpose
- One line stands for the two wall faces at each doorway. It lies on the face of the chamber, about 3 px from the middle of the door. The door check therefore finds no line at eight of the ten doors; the openings are there.
- The rim of the two terraces follows the line of the windows, as on the game map. The ledges outside the windows, the rock spurs and the towers are left out.
- Blind niches, pillars, raised floor ornaments and the posts of the teleporters have no line.

## Unsure
- Whether people can get down to the window terraces. No way down was seen in the data. Their walls are drawn at full strength; if they count as unreached floor (F-03), their lines should be paler.
""")
