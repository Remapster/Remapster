import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The four pools at the ends of ways are all pond green now, as W-12 and L-01 ask, and both ends of the river have the red-brown bar of E-15. Walls, ways, exits and names are as before. One blemish for compose is left: the glow of the exit sign at z45a pales the lines beside it."
d['new']=[]
d['changes']=[
{"id":"F006","status":"fixed","why":"water.west-pool, water.camp-pool and water.east-pool have the pond fill up to the same walls, no gold is left at them, and they match water.north-pool"},
{"id":"F007","status":"fixed","why":"barrier.north and barrier.west are red-brown bars with a dark line on both long sides and end on the walls; whether the stakes always close the river is asked of the editor in the handoff river-ends"},
{"id":"F008","status":"open","why":"compose ran again, but the glow still fades the east end of ledge-971 and wall-962 beside the sign"}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes')
t=r[i:]
def s(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
s("to the gold pool (L-9)","to the pool (L-9)")
s("to the gold pool in H-10","to the pool in H-10")
s("The gold pools at E-8, H-10 and L-9 are raised, and so are the stakes at the river's two ends (D-7, H-6).","Those at E-8, H-10 and L-9 are green too now, and the river's two ends (D-7, H-6) read as shut by their red-brown bars.")
s("the sign's glow pales the lines beside it, raised.","the sign's glow pales the lines beside it (F008, open).")
s("**The stakes in the river.** That they never open is read from the data. At the west end I saw the stakes only from a bad angle.","**The stakes in the river.** They have the bar of E-15 now. That they never open is read from the data, and in the 3D view they leave gaps. The handoff river-ends asks the editor; if people can pass, the bars come out.")
h="""# Review r1 of map 149/0 (Davoi), regeneration ticket of 2026-12-31

The decorator has fixed both findings. The three gold pools (E-8, H-10, L-9) are pond green like the north pool (F006), and the river's two ends have the red-brown bar of E-15 (F007). One low finding for compose stays open: the glow of the exit sign at z45a pales the lines beside it (F008). Nothing sends the map back.

The ticket asked for the opposite: a gold north pool. W-12, dated 2026-12-31, makes a hollow with water in the data a pond, and the brief lists all four pools with deep water. All four have one fill now, as the ticket wanted, but it is green. F005 was withdrawn in r0 for this reason.

r0 looked at all 44 cells, r1 at the 31 round the changes.

"""
open('out/report.md','w').write(h+t)
