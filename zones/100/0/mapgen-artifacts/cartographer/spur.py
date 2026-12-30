import re,json
p='out/drawing.svg'; s=open(p).read()
a="L846,948 L843,964 L845,972"; b="L845,972 L843,964 L846,948"
n=["846,948","854,949","861,952","868,953","871,959","868,964","857,968","845,972"]
assert s.count(a)==1 and s.count(b)==1
s=s.replace(a,' '.join('L'+x for x in n)).replace(b,' '.join('L'+x for x in n[::-1]))
r=" M871,959 L868,964 L862,964 L858,961 L857,955 L861,952 L868,953 Z"; assert s.count(r)==1; s=s.replace(r,'')
s,k=re.subn(r'<path id="wall-tfebdb"[^>]*/>\n','',s); assert k==1
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('arches-stay','hill-gaps')]
dr=["decorator","reviewer"]
h+=[
{"id":"hills-closed","for":dr,"applies_to":{"box":[842,736,1150,1340]},"text":"The rows of low hills are closed now, by saddles-rocks-g-6, hillocks-closed and saddles-closed-other: nobody gets over their saddles in the game. Each row is a closed outline with bare paper inside, or a small rock tied to the next by one line along a narrow rock neck (wall-1, wall-5, wall-6, wall-10, wall-tb0847), with floor on both sides of the line. The walkable data still has floor over the saddles; that is no mistake here. The three arches (ledge-3, ledge-4, ledge-5) are gone. The rock at (1088, 1151) is now part of the east cliff, wall-tb183b. Clear trees, tufts or labels that stand on the new outlines."},
{"id":"hill-ways-open","for":dr,"applies_to":{"box":[842,736,1240,1340]},"text":"The wide ways between the rows stay open, for example x 936 to 984 at y 990, x 1064 to 1097 at y 1025, x 1032 to 1048 at y 1150 and x 1206 to 1225 at y 1215: the ground there is nearly level."},
{"id":"spur-saddle","for":["reviewer","editor"],"applies_to":{"box":[842,944,874,974]},"text":"One more saddle is closed that no remark names: between the cliff spur at (846, 948) to (845, 972) and the small rock at (864, 958), which is now part of the cliff wall-tbffc1. Nobody has tried it in the game. The simulated walker does not get over it, its easiest way up is as steep as at the saddles that were tried, and the game map draws the ridge closed there. If someone gets over it in the game, open it again."},
{"id":"oubliette-ledge-line","for":dr,"meant":True,"applies_to":{"box":[660,966,700,986]},"text":"ledge-6 closes the mouth of the cave way from Bostaunieux Oubliette (z2se), by oubliette-ledge: the cave floor lies about 8 yalms above the bay. People only arrive here and drop down to the east, so the exit is not reached from the field. By E-09 it needs a red one-way arrow across the ledge, pointing east, at about (694, 976), and no brown exit arrow."},
]
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
