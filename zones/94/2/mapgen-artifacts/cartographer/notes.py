import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='islet':
        e['text']="The islet in the pond is drawn as the game map draws it. Nobody seems to reach it: water all round, no bridge or walkway. Its line has half its strength on purpose (data-unreached, remark islet-paler-line, finding F002); class, shape and floor are as before."
    if e['id']=='grove-yard':
        e['text']+=" The lines of the yard and of its open end have half their strength on purpose (data-unreached on wall-t8715a and floor-2, remark grove-yard-paler-lines); the road farther south keeps full strength."
d=[e for e in d if e['id']!='paler-parts-ask']
d.append({"id":"paler-parts-ask","for":["editor","reviewer"],"applies_to":{"box":[536,700,704,992]},"text":"For an editor to confirm: the game map gives both the grove yard and the islet its floor colour, so only one of the two conditions of F-03 holds, and F-03 leaves that case to an editor. In the yard the walkable floor is missing in an exact rectangle, x 576 to 704, y 736 to about 991, while the texture map shows ground, the house and its porch there. That may be a gap in the data and no proof that players cannot get there. The paler lines follow Bev's remarks; if players do reach the yard, take data-unreached off wall-t8715a and floor-2."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F002","reply":"fixed","text":"wall-t28aa7 has data-unreached=\"1\"; the preview shows the islet's line at half strength. Class, shape and floor are unchanged, and the handoff entry islet now says that the pale line is meant.","changed":["wall-t28aa7"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
s=s.replace("""First drawing. There were no remarks and no findings.
""","""Regeneration run. The drawing goes on from the last run; only three marks were added, no shape was changed.

## Remarks and findings

- islet-paler-line and F002: done. The islet's line (wall-t28aa7) has half its strength.
- grove-yard-paler-lines: done. The yard's wall (wall-t8715a) and the sides of its open end (floor-2) have half their strength. The road farther south is as it was.
""").replace("- Whether players can get to the grove's house. Its lines have full strength.","""- Whether players can get to the grove's house. The walkable floor is missing there in an exact rectangle (x 576 to 704, y 736 to about 991), though the texture map shows ground and the house: this may be a gap in the data. Its lines are pale, as the remark asks.
- The game map gives the yard and the islet its floor colour. F-03 leaves such a case to an editor, so an editor should confirm both.""").replace("## Drawn\n","## Drawn (from the last run)\n")
open(p,'w').write(s)
