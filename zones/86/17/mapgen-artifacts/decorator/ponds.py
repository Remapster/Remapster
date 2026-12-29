import subprocess
def cr(p,first=True):
    s="M%d,%d"%p[0] if first else ""
    for i in range(len(p)-1):
        a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,len(p)-1)]
        s+=" C%d,%d %d,%d %d,%d"%(round(b[0]+(c[0]-a[0])/6),round(b[1]+(c[1]-a[1])/6),round(c[0]-(d[0]-b[0])/6),round(c[1]-(d[1]-b[1])/6),*c)
    return s
def ln(p): return "M"+" L".join("%d,%d"%a for a in p)
def q(*a): subprocess.run(["./mgpy","svgq.py",*a],check=True)
def add(i,cls,d,x=""): q("add","everbloom-hollow",f'<path id="{i}" data-layer="water" class="{cls}" {x} d="{d}"/>')
U='data-unreached="1"'
q("rm",*["water."+n for n in ("basin-north-west","basin-north-west-edge","basin-north-west-shore","pond-north-east","pond-north-east-edge","pond-north-east-shore")])
e=[(999,891),(1008,893),(1015,888),(1021,880),(1020,874),(1018,869)]
s1=[(1018,869),(1015,876),(1007,879),(999,873),(998,860),(1003,855),(1013,862)]
s2=[(1013,862),(1007,851),(999,845),(986,844),(973,850),(966,858),(968,868),(975,875),(986,877)]
add("water.basin-north-west","rm-f-pond",ln(e)+" L1013,862"+cr(s2,0)+" L994,882 Z")
add("water.basin-north-west-edge","rm-s-water_edge",ln(e))
add("water.basin-north-west-shore","rm-s-water_edge",cr(s2))
e=[(1099,868),(1097,876),(1099,882),(1105,888),(1114,888)]
s=[(1104,864),(1111,865),(1118,869),(1120,877)]
add("water.pond-north-east","rm-f-pond",ln(e)+" L1118,883 L1120,877"+cr(s[::-1],0)+" Z")
add("water.pond-north-east-edge","rm-s-water_edge",ln(e))
add("water.pond-north-east-shore","rm-s-water_edge",cr(s))

q("rm",*[f"stairs.slope-{s}-{i}" for s in ("west","east") for i in range(1,6)])
B={"west":[[(985,925),(998,930),(1014,933)],[(983,930),(997,935),(1013,937)],[(981,935),(995,940),(1012,941)],[(978,941),(993,945),(1011,946)],[(976,947),(993,950),(1010,950)]],
"east":[[(1191,989),(1178,994),(1162,997)],[(1193,994),(1179,999),(1163,1001)],[(1195,999),(1181,1004),(1164,1005)],[(1198,1005),(1183,1009),(1165,1010)],[(1200,1011),(1183,1014),(1165,1014)]]}
for s,bs in B.items():
    for i,b in enumerate(bs,1):
        q("add","everbloom-hollow",f'<path id="stairs.slope-{s}-{i}" data-layer="stairs" class="rm-s-stair" d="{cr(b)}"/>')
