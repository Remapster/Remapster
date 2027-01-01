import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both gates of remark shut-gates are drawn as wall lines from jamb to jamb, the gate between the square halls is open, and every hall can still be reached another way. The rest agrees with the height map and nothing new is wrong. Left are the two ways ledge ends are finished (compose) and the marker off the floor (data)."
d['remarks']={"cartographer:shut-gates":"followed"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"accepted","why":"The levels still look alike, but the reason for refusing is good: mg tone names a least span of 120 yalm, 30 on each side of the main floor, and a step of 15 yalm, while the halls lie between about -5 and 6. So no heights the cartographer sets can part them. H-01 says a map with little height hardly changes colour, and the ledges and their shadows still show each drop. A smaller least span is for the editors to decide."},
{"id":"F002","status":"open","why":"Still so in the finished map: ledge-32 to ledge-39 narrow at their open end, ledge-1, ledge-60 and ledge-61 are cut off square, though all end where a ramp comes level with the floor."},
{"id":"F003","status":"open","why":"The brief still lists map_to_a at (1122,1850), on empty paper about 210 px south of the last floor. No role can move it; an editor has to say where it belongs."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert a in r,a; r=r.replace(a,b)
i=r.index('## Routes')
r='''# Review r0, map 37/125 (Temenos), regeneration ticket #1633

All 55 cells were looked at. The remark shut-gates is followed: wall-73 (H-6) and wall-74 (H-11) close the two gates from jamb to jamb, the gate at (1024,1184) in H-9 and the door at (928,1472) in G-12 are open, and the floor on both sides keeps its strength. No new findings. F001 (tone of the levels) is accepted; F002 (ledge ends, compose, low) and F003 (marker map_to_a, data, medium) stay open for the editors.

'''+r[i:]
sub("- South corridor, west to east: G-11, H-11, I-11. Open through one doorway; both outer ends are doors that never open and are drawn as walls.",
"- South corridor, west to east: G-11, H-11, I-11. Shut in the middle by wall-74, as the remark asks; the way round is G-10, G-9, H-9, I-9, I-10. Both outer ends are doors that never open and are drawn as walls.\n- North crossings, west to east: G-6, H-6, I-6. Shut in the middle by wall-73, as the remark asks; the way round is the north hall (G-5, H-4, I-5) or the great hall (G-7, H-8, I-7).")
sub("but the levels are hard to tell apart (finding)","but the levels are hard to tell apart (F001, accepted)")
sub("## Cleared up\n","## Cleared up\n\n- The two shut gates: the texture has a dark bar at every doorway of the map, so that bar proves nothing. Only at these two do pale leaves stand on both sides of it, which fits the remark. That they never open rests on Bev's check; the pictures cannot show it.\n- With both gates shut, svgq.py reach still finds one island: no hall is cut off.\n")
r=r.replace("walls.\n\n\n","walls.\n\n").replace("## Cleared up\n\n- The two","## Cleared up\n\n- The two").replace("no hall is cut off.\n\n- The ledge","no hall is cut off.\n- The ledge")
r=r.rstrip()+"\n- Whether the levels should differ more in tone: that needs a smaller least span in mapgen, an editors' decision.\n"
open('out/report.md','w').write(r)
