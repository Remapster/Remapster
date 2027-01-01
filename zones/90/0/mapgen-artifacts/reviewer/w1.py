import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The four gates on the ways to the exits now read as shut: two thin lines cross each gap from block to block, as the ticket and R-03 ask. Blocks, walls and floor are as before, and nothing new was found."
d['new']=[]
d['changes']=[{"id":"F003","status":"fixed","why":"at zoom 16 each of the four gaps has two straight ink lines 1.5 px thick, 2.5 px apart, touching both blocks and sticking out past neither; the space between is plain and walls and floor go on through"}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
i=s.index("## Routes")
s="""# Review r1 of 90/0

The 24 cells this round needs were looked at, and each gate at zoom 16. F003 is fixed: two thin lines now close the gap of each of the four gates (R-03), and blocks, walls and floor are as before. There is no new finding and none is open.

"""+s[i:]
R=[("the way is clear, but the shut gate reads as open: raised.","clear up to the gate, which now reads as shut (F003, fixed)."),
("the shut gate reads as open: raised.","the gate now reads as shut (F003, fixed)."),
("The walls rightly stay open there; the two thin lines of R-03 are missing (the new finding).","The walls rightly stay open there; the two thin lines of R-03 are on decorations, which `doors` does not read.\n- `reach` names the four gates and the boulders as drawn over a narrow way from side to side: meant."),
("so the two lines will be very short. Look at them at full size once they are drawn.","so the two lines are very short. Seen from afar, the pair and the blocks run together into one bar; it still reads as shut.")]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
