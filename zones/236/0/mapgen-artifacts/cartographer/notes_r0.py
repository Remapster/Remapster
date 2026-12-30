import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='harbor-way-tunnel':
        e['text']="People walk under Harbor Way from the quay to the back yard. The street above is the upper level: its edge runs on without a gap over both mouths (ledge-9 at y 733, ledge-10 at y 826), as harbor-way-edge-over-tunnel asks. The two dashed lines at x 992 and x 1005 are the tunnel's sides and end at these edges. The lines across the mouths are the street's edge above, not a shut tunnel. Nobody gets up or down between the street and the yard or the quay here: no arrow."
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("No feedback and no open findings. The drawing was made new from the traced lines, the pictures and the brief.",
"""A run for a regeneration ticket, with one new remark and no open findings. The drawing goes on from the last run.

## The remark

- harbor-way-edge-over-tunnel: done. Two built wall lines close Harbor Way's edge above the tunnel, from (992,733) to (1005,733) and from (992,826) to (1005,826). They share their end points with the ledges on both sides. The two dashed sides end at them. The height maps agree: the street is at about 3 to 4 yalms there, the yard and the quay at about -5.
- Nothing else in the drawing changed.""")
r("- The tunnel under Harbor Way is a covered way with dashed sides and open mouths.","- The tunnel under Harbor Way has two dashed sides. The street's edge runs on above its mouths.")
r("- The covered way's mouths leave a gap in Harbor Way's ledge above them.","- The tunnel's sides keep the class of a covered way. For a tunnel under other floor, E-08 now asks for dashes as under a bridge (F-07). They stay as they are, because the remark says that nothing else changes.")
r("The drops still listed beside walked floor were not looked at one by one.","`svgq.py finish` lists 6 short drops beside walked floor, up to 2 yalms down and under 2 yalms long. They were not looked at one by one.")
open(p,'w').write(s)
