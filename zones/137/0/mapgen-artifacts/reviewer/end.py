import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well and every way, tunnel and exit is right, but it has only part of what the ticket asks: ledge-1 is drawn at I-8, the line on the snow drift at G-8 is still missing (F005, low). ledge-t589aa is still there too, and stays by W-05, as the ground steps about 4 yalms on both sides of it."
d['changes']=[
{"id":"F005","status":"open","why":"Looked at the spot and measured it: no line is drawn, and the drift stands at 25.3 to 25.5 yalm over 22.5 to 22.7 on both sides, up to 3.5 yalms at its east end. The ticket asks for the same line. Right: one short open ledge from (904, 972) by (912, 976) to (921, 981)."},
{"id":"F001","status":"accepted","why":"ledge-1 is drawn. The ticket asks to take ledge-t589aa out because the walkable floor runs over it, but W-05 says that floor does not tell, and the style guide ranks before the ticket. Measured across it: 6.6 to 10.5 yalm up and 10.3 to 6.4 down, and barriers.geojson has a face there. So it stays."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## Routes'); j=r.index('## Unsure of')
head="""# Review r0 of Xarcabard [S] (137/0)

All 38 cells looked at. No role reran, and the map has only part of what the ticket asks:

- I-8, a ledge along the drift from (1168, 1074) to (1190, 1078): done, it is ledge-1.
- I-8, take ledge-t589aa out: not done, and I do not ask for it. The ticket's reason is that the walkable floor runs over it; W-05 says that this floor does not tell. Measured, the ground steps about 4 yalms on both sides, and barriers.geojson has a face there. F001 stays accepted.
- G-8, a ledge from (904, 972) by (912, 976) to (921, 981): not done. F005 stays open, low, for the cartographer.

No new finding. A low finding does not send the map back, so the cartographer has to be sent on purpose if the ticket's ledge at G-8 is to be drawn in this run.

"""
tail="""## Unsure of

- ledge-t589aa. The ticket and W-05 disagree. If an editor has tried in the game that people walk over this drift, that goes before my measurement, and the line should go.
"""
old=r[j:].split('\n')
tail+='\n'.join(l for l in old if l.startswith('- '))+'\n'
open('out/report.md','w').write(head+r[i:j]+tail)
