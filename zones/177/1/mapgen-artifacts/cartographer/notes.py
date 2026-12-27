import json
R='out/'
H=[e for e in json.load(open(R+'handoff.json')) if not e['id'].startswith('exit-over-floor')]
def mb(b): return [2048-b[2],b[1],2048-b[0],b[3]]
T={'northwest':([516,405,531,427],"The stairway ends open at x 528, where the game map ends it at about x 535, with no fading piece past the exit: one would run into the corridor to the next map beside it. The blunt ends of its two walls are meant."),
'north-left':([789,440,811,474],"The stairway ends at the corridor's north wall, as on the game map. In the data it goes on over the corridor for about 16 px, up to the door, 24 yalms above; that piece is left out so that the corridor reads as open."),
'west':([388,1045,410,1067],"The stairway ends open just before the corridor, as on the game map. In the data it goes on for about 10 px more, up to the door, 24 yalms above the hall. The blunt ends of its two walls are meant. Nobody steps from here to the hall floor."),
'southwest':([452,1493,474,1515],"The stairway ends at the corridor's wall, as on the game map. In the data it goes on over the corridor for about 20 px, up to the door, 24 yalms above; that piece is left out so that the corridor reads as open."),
'south-left':([853,1692,875,1724],"The stairway is drawn to its real end at the door, 24 yalms above the hall, and ends open there with no fading piece, which would lie over the hall. The blunt ends of its two walls are meant. Nobody steps from here to the hall floor.")}
for n,(b,t) in T.items():
    for side,bx in (('',b),('-mirrored',mb(b))):
        H.append({"id":f"exit-stairs-end-{n}{side}","for":["decorator","reviewer"],"text":t,"applies_to":{"box":bx},"meant":True})
S={'northwest':[404,405,530,553],'north-left':[662,340,812,474],'west':[276,1046,410,1194],'southwest':[342,1366,474,1515]}
for e in H:
    for n,b in S.items():
        if e['id']=='stairs-'+n: e['applies_to']['box']=b
        if e['id']=='stairs-'+n+'-mirrored': e['applies_to']['box']=mb(b)
json.dump(H,open(R+'handoff.json','w'),indent=1)
json.dump([
{"id":"F003","reply":"fixed","text":"The stairs now end where the game map ends them, at all six places. D-12 and L-12: at the corridor's wall (x 472 and 1576); the corridor runs through to the hall with both walls solid, and its hidden pieces are gone. F-4 and J-4: at the corridor's north wall (y 472), so nothing crosses the corridor; its south wall is solid all the way. C-8 and M-8: at x 408 and 1640, so the corridor's mouth is open at its full width. The handoff entries that called the old ends meant are replaced. The corridor walls are now single lines with new ids.",
 "changed":["wall-54","wall-55","floor-40","wall-101","wall-102","wall-67","wall-68","floor-46","wall-103","wall-104","wall-39","wall-40","floor-31","wall-43","wall-44","floor-32","wall-31","wall-36","wall-45","wall-48","wall-99","wall-100","wall-8","wall-9","floor-9","wall-25","wall-26","floor-21"]},
{"id":"F001","reply":"fixed","text":"The passages to 177/2 and 177/5 now go on north by themselves to y 414, with both walls, and fade out. The piece past the exit stairs (floor-10, floor-22) is gone rather than shortened: I tried it ending short of the corridor, and it was too short to fade and left hard edges. The stairs are plain floor to x 528 (1520 mirrored), past the zone line, and end open there, 8 px short of the corridor.",
 "changed":["floor-11","floor-23","floor-8","floor-20"]}],open(R+'replies.json','w'),indent=1)
t=open(R+'report.md').read()
t=t.replace("round r0","round r1",1).replace("First drawing. There were no remarks and no findings.","""Two findings, both fixed. There are no remarks.

- F003: at D-12, L-12, F-4, J-4, C-8 and M-8 the stairways now end where the game map ends them. The corridors under them are open, with solid walls.
- F001: the passages at D-4 and L-4 go on north and fade by themselves. The fading piece past the stairs beside them is gone.""")
i=t.index("- The two exits at D-3"); j=t.index("## Unsure")
t=t[:i]+"""- No stairway has a fading piece past its exit: other floor or a corridor lies there. At six of them the last 10 to 20 px, up to the door, are left out, as on the game map.

"""+t[j:]
i=t.index("- The eight exits"); j=t.index("- The height tones")
t=t[:i]+"""- The stairways that end open (D-3, L-3, C-8, M-8, G-13 and I-13) may look abrupt until the decorator's stairs and arrows are there. The two in the south still reach their real end over the hall, about 10 px further than on the game map.
"""+t[j:]
open(R+'report.md','w').write(t)
