import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has what the ticket asks for: the exit to Promyvion - Vahzl has its name and arrow at the end of the stair corridor, and the way past it fades out. Rooms, corridors, hall, pit and lifts are as before. Nothing is left to fix."
d['coverage']['G-8']="unchanged: upper west corridor fades out, side stairs and pit corner joined; clean"
d['changes']=[
{"id":"F004","status":"fixed","why":"Promyvion - Vahzl stands in exit lettering west of the way, and its dark brown arrow points north from (704, 912), where the way has faded out. Name and arrowhead are clear of each other and of every wall. The arrow lies along the grid line at x 704 and still reads clearly."},
{"id":"F005","status":"fixed","why":"floor-16 carries the corridor on from y 960 in the same tone with no seam. Both side walls go on, solid, and fade out with it, and no line stands across. The fade beside wall-t5040c, 6 px away, looks clean."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r(s[:s.index('## Why an exit')],"""# Review r1, map 9/15

The map has what the ticket asks for: the exit to Promyvion - Vahzl has its name and arrow, and the way past it fades out. F004 and F005 are fixed, and there are no new findings. Before, in r0, F002 was fixed and F003 withdrawn.

""")
r("clear down to (704, 960), where the map does not say why the way ends. Raised.","clear; the way goes on past (704, 960), fades out, and the arrow and name say where it leads (F004, F005).")
i=s.index("- The corridor's east wall runs 6 px"); j=s.index("- The walk along the hall's"); s=s[:i]+s[j:]
r("- lint: its gap and loose end are the open end at (704, 960).","- lint: its one gap, at (717, 960), is where the corridor's wall goes on past the exit, 6 px beside the upper west corridor. They are two corridors, so nothing is to be joined.")
open(p,'w').write(s)
