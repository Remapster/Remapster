import json,re,subprocess
s=open('out/drawing.svg').read(); old=open('drawing.svg').read()
g=lambda t:dict(re.findall(r'<path id="([^"]+)"[^>]* d="([^"]*)"',t))
n,o=g(s),g(old)
ch=[i for i in o if n.get(i)!=o[i]]
bas=['wall-48','wall-49','wall-50','ledge-1','ledge-2','ledge-3']
json.dump([
{"id":"F004","reply":"fixed","text":"All eight chambers and the round bays of the great hall are arcs of radius 28 now (A28 28), and the floor's edge runs along the same arcs. Their ends stay on whole px, so the line lies up to about 1 px off the true circle near some openings. Corridors, openings and the hall's straight diagonal sides are as they were. So that no chamber is split mid-circle, wall-9 went into wall-te5674, and wall-33 and wall-34 into wall-tf498a; a short piece of wall-t1ab36 went to wall-te5674. I drew from the finding's text; 204/1 and 204/14 are not in my folder.","changed":[i for i in ch if i not in bas]},
{"id":"F005","reply":"fixed","text":"Each basin now has a rounded inner end, an arc of radius 6 that reaches about 8 px into the hall, as the rim does in the data. wall-48, wall-49 and wall-50 are closed outlines that run round it, and the hall's floor stops at them. They take the place of ledge-1, ledge-2 and ledge-3, which are gone. The decorator's three fills have to follow the new outlines; the paths are in the handoff. I could not compare with wall-42 of 204/1, which is not in my folder.","changed":bas+['floor-1']},
],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e,w,f in (('basins','wall-48','water.basin-nw'),('basin-ne','wall-49','water.basin-ne'),('basin-se','wall-50','water.basin-se')):
    x=next(q for q in h if q['id']==e)
    first={"basins":"Low basin (floor -3.8 yalm, about 3 yalm under the chamber) with a small water surface; the game map draws it green. There are three of them. ","basin-ne":"Low basin with water, as at the northwest chamber. It belongs to the great hall. The floor data joins its far end to the round chamber northeast of it; the surveyor saw a closed wall there, so land stays between them on purpose. ","basin-se":"Low basin with water, as at the northwest chamber. "}[e]
    x['text']=first+f"Its outline {w} is closed on purpose: the rounded inner end, about 8 px into the hall, is the rim, a drop people cannot walk back up. No floor is drawn in it, so that the water shows. Changed in r2: {f} has to follow the new outline, d=\"{n[w]}\"."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("report, round r1","report, round r2").replace("## This round\n","## This round\n- F004, fixed: the round chambers and the bays of the great hall are arcs of radius 28, with the floor along them.\n- F005, fixed: the three basins have a rounded inner end, about 8 px into the hall. The decorator's water has to follow.\n\n## Round r1\n")
a="- The ledges of the basins lie on the chamber's round wall, up to 4 px from the true rim.\n"; assert a in r
r=r.replace(a,"- The inner ends of the basins are plain arcs, about 1 px inside the true rim.\n").replace("each with a ledge at its rim","each with a closed outline round its rim")
r=r.replace("## Unsure\n","## Unsure\n- Whether the arcs and the basins match 204/1 and 204/14 line for line: those maps are not in my folder.\n")
open('out/report.md','w').write(r)
print(ch)
