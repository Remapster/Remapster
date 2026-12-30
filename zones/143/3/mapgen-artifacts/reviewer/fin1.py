import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The red one-way arrow this run is for is on the map: it points into the mines across the step in the south tunnel. The boat to Zeruhn Mines has one too. Only the blunt ends of the canal's lines are left, a low one for compose."
d['coverage']['E-8']="the canal fades out; its four lines still end blunt at x 640 (F005, compose)"
d['new']=[]
d['changes']=[
{"id":"F005","status":"open","why":"Unchanged: the four lines at x 640 still end blunt, and nothing changed at x 1536. It is for compose, so for the editors."},
{"id":"F008","status":"fixed","why":"one-way.waughroon-south points north in the middle of the tunnel, across the step, clear of both walls and easy to see at normal size. It stands about 17 px north of the exit line; that is right, as one arrow serves the step and the exit, and no way branches off between them."},
{"id":"F009","status":"fixed","why":"ledge-27 crosses the tunnel from wall to wall at the step, and the arrow crosses it. The low spot by the west wall, about 0.8 yalm, still has a sharp edge, so no gap is needed (W-05)."},
{"id":"F010","status":"fixed","why":"one-way.zeruhn-boat points west along the boat's rail, on the water, clear of the platform, the bridge and the bank. It is no duplicate of F004: that one was about the drawn tubs, which stay out; this one is about the missing arrow."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
def r(a,b):
  global s
  assert a in s,a
  s=s.replace(a,b)
i=s.index('## Routes')
s="""# Review r1 for the regeneration ticket, 143/3, Palborough Mines

The red one-way arrow the ticket asks for is on the map, in the south tunnel (I-9). F008 (that arrow), F009 (the step's line) and F010 (the arrow of the boat to Zeruhn Mines) are fixed. F005, the blunt ends of the canal's lines, stays open: low, for compose. No new findings.

"""+s[i:]
r("It looks like a second way out, though people only arrive here; raised, with the step near y 1183.","The red arrow across the step shows that people only come in here (F008, F009).")
r("The name and its leader show the place; nothing shows that it is one way; raised as low.","The name and its leader show the place, the red arrow that the boat only leaves (F010).")
r("so E-09 covers it, but the ticket's list leaves it out. An editor may have meant that.","so it has a red arrow now (E-09), though the ticket's list leaves it out. If an editor meant that, take one-way.zeruhn-boat out.")
r("- **The step in the south tunnel.**","- **The arrow of the south way** stands at the step, about 17 px north of the exit line, and not in I-10, where the ticket has the marker.\n- **The step in the south tunnel.**")
r("the one island is the tunnel behind the west rockfall, meant (F-03).","the island is the tunnel behind the west rockfall, meant (F-03). Exit z3z4 counts as shut because of the step's line; people only arrive there, so that is meant too.")
r("The step at y 1183 is raised.","The step at y 1183 has its line now.")
open('out/report.md','w').write(s)
