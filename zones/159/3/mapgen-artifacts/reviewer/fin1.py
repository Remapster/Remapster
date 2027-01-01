import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave to Den of Rancor now ends open to the south, with its arrow in the opening. Both remarks of the ticket are still followed, and all doors and ways are open. Only one low finding is left, for compose."
d['new']=[]; d['remarks']={}
d['changes']=[{"id":"F004","status":"fixed","why":"floor-40 ends open from (1390,1216) to (1426,1216), no line runs across, both sides fade out, and the arrow starts at the middle of the opening and points south"},
{"id":"F002","status":"open","why":"nothing changed there: the north ends of ledge-1 and ledge-2 are still cut square at full width; for compose, low"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
q='out/report.md'; s=open(q).read()
i=s.index('## Routes')
s="""# Review r1 of the run for the regeneration ticket, map 159/3

The 7 cells asked for are looked at. F004 is fixed: the cave to Den of Rancor ends open to the south (K-9), and its arrow starts in the opening. Both remarks of 2026-12-30 (garden-pond-wall, west-exit-way-shorter) are still followed. Nothing new. F002 stays open, low, for compose.

"""+s[i:]
s=s.replace("Raised: the end of the cave looks shut to the south.","Clear; the end that looked shut in r0 is open now (F004).")
s='\n'.join(l for l in s.split('\n') if 'Severity in K-9' not in l)
open(q,'w').write(s)
