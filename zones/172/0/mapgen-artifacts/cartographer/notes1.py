import json
p='out/handoff.json'; h=json.load(open(p))
def put(i,e): h[[k for k,x in enumerate(h) if x['id']==i][0]]=e
put('southwest-pool-water',{"id":"southwest-pit","for":["decorator","reviewer"],"applies_to":{"box":[985,1428,1010,1452]},
"text":"The hollow at the west end of the southwest tunnel is now a pit (wall-11, data-pit), by F004 and W-12, though the game map tints it green. It is dark and falls from about -8.7 to -13, people are stopped at its edge, and the brief's list of all water has only the canal. The cartographer has no water.webp. Decorator: please check it at this box. With no water there, take out water.pool and water.pool-edge. If there is water after all, say so, and the outline goes back to an open pond. This replaces southwest-pool-water."})
put('chamber-upper-steps',{"id":"chamber-shelves-closed","for":["decorator","reviewer"],"applies_to":{"box":[1047,1099,1193,1193]},
"text":"The three closed shapes on the west, east and south wall of the great chamber are raised rock shelves nobody can get onto, 1.5 to 2.5 yalm above the ground before them (ledge-7, ledge-8, ledge-9, by F003). They are bare paper on purpose: no floor, no hole and no pit. The game map does not draw them. This replaces chamber-upper-steps."})
c=[e for e in h if e['id']=='chamber-clutter-left-out'][0]
c['text']="Sheds, crates, the rubble heap, the lower rock steps and the raised strips 2 to 3 px wide along the sides of the great chamber are left out, as on the game map. The three wide shelves are drawn: see chamber-shelves-closed. The same goes for the shelves in the four cells and the crates in the hall round (1059, 792) and (1050, 803)."
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
json.dump([
{"id":"F003","reply":"fixed","text":"One natural ledge now runs along the edge of each shelf, both ends on the outer wall, and the floor behind it is taken out. The course is taken from the height map, so it differs from the listed points by a few px in places. The east one starts further north, at (1189, 1099), and ends at (1189, 1134); the west one ends at (1051, 1141). The outer wall is unchanged. The lower steps and the strips 2 to 3 px wide have no line.","changed":["ledge-7","ledge-8","ledge-9","floor-9"]},
{"id":"F004","reply":"fixed","text":"The hollow is now one closed outline with data-pit=\"1\", with its edge towards the tunnel closed. Reason: the brief lists all the water in the data and has only the canal, which it finds although the 3D view shows no surface there; the hollow is dark in the pictures and people are stopped at its edge. I have no water.webp, so the last check is the decorator's: the handoff southwest-pit asks for it, and for water.pool and water.pool-edge to be taken out. If water.webp shows water there, the outline has to go back to a pond.","changed":["wall-11","wall-t60681"]}],
open('out/replies.json','w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("round r0\n","round r1\n")
r("One new remark, canal-bank-ledges, and no open findings. Only the six ledges are new; the rest of the drawing is as the last run left it.","This run: one new remark, canal-bank-ledges, drawn in r0, and two findings, F003 and F004, answered in r1. The rest of the drawing is as the last run left it.\n\n## Findings\n- F003: done. The three raised shelves in the great chamber have a ledge along their edge, taken from the height map, and bare paper behind it.\n- F004: done, with one check left. The dark hollow in the southwest is a pit now, no pond. The brief's list of all water has only the canal. The decorator has water.webp and is asked to confirm it and to take the pond out.")
r("rubble, shelves and the rock steps in the great chamber are left out.","rubble, shelves in the cells, and the lower rock steps and narrow raised strips in the great chamber are left out.")
i=s.index("- Southwest pool, (997"); j=s.index("- Water work, south strip")
s=s[:i]+"- Southwest pit, (997, 1440): the game map tints it green. That it is dry rests on the brief's water list, as water.webp was not in the folder. Until the decorator takes the pond out, the two may lie over each other.\n"+s[j:]
i=s.index("- Great chamber: the upper"); j=s.index("- The drops check")
s=s[:i]+s[j:]
open(p,'w').write(s)
