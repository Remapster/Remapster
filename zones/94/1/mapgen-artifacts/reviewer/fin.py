import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The south end of the Blacktea River is open now: its banks stop apart and the water fades out between them. The pale link between the guild houses has lost its dark ends. All ways read as they should, and nothing new was found."
d['remarks']={"cartographer:blacktea-south-end-open":"followed"}
d['new']=[]
d['changes']=[{"id":"F011","status":"fixed","why":"at zoom 16 each side that the link shares with a house has one evenly pale line, and the dark strip and corners are gone; the houses are pale and whole as before"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## Routes')
head='''# Review r0 for regeneration ticket #900, 94/1, Windurst Waters [S]

All 78 cells looked at. The new remark blacktea-south-end-open is followed: no line crosses the river's south end, the two banks end apart at y 1568 and the water fades out between them. F011 is fixed. No new findings, and none is open.

## Unsure

- **The river's end** lies at the edge of the data, y 1568; the game map draws the river on to about y 1700. I did not compare the end with map 94/2, which is not in this folder.
- **The name Culinarians' Guild** stays at full strength though nobody can get to the houses. No remark asks to take it out, and the rule on names of closed buildings (N-15) is for alternates only.
- **The gate from the east.** Nobody knows yet whether people can come out to the west (east-gate-from-east-open-question). The map shows it closed from both sides.
- **The road east** ends at the edge of the data with no name; I do not know where it leads.

'''
r=head+r[i:]
r=r.replace("the river's banks, which the drawn end of the river joins","the river's two banks, which end apart on purpose")
r=r.replace("- drops: the list is the same as in the last run, and the drawing did not change there.","- drops: the list is the same as in the last run.")
open('out/report.md','w').write(r)
