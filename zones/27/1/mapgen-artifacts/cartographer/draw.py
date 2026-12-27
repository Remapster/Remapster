import re
def P(pts,close=False): return "M"+" L".join(f"{x},{y}" for x,y in pts)+(" Z" if close else "")
def pts(s): return [tuple(map(int,p.split(","))) for p in s.split()]
A=pts("320,499 397,499 397,627 499,627 499,544 486,544 486,538 480,538 480,486 486,486 486,480 538,480 538,486 544,486 544,499 704,499")
B1=pts("320,525 371,525 371,720 397,720 397,653 525,653 525,544 538,544 538,538 544,538 544,525 627,525 627,653 755,653 755,757 765,778")
B2=pts("765,778 767,783 755,795 755,869 795,909 869,909 876,902")
B3=pts("876,902 883,902 883,1037 1011,1037 1011,1139 820,1139 820,1165 883,1165 883,1293 909,1293 909,1165 1139,1165 1139,1293 1248,1293")
B4=pts("1248,1293 1248,1306 1254,1306 1254,1312 1267,1312 1267,1387")
C1=pts("704,525 653,525 653,627 781,627 781,762")
C2=pts("781,762 781,769 795,755 869,755 909,795 909,869 902,876")
C3=pts("902,876 900,881 909,892 909,1011 1011,1011 1011,948 1037,948 1037,1139 1165,1139 1165,1267 1248,1267")
C4=pts("1248,1267 1248,1254 1254,1254 1254,1248 1267,1248 1267,1242 1293,1242 1293,1248 1306,1248 1306,1254 1312,1254 1312,1306 1306,1306 1306,1312 1293,1312 1293,1387")
G=pts("505,499 505,512 499,512 499,519 512,519 512,532 531,532 531,544 538,544 538,525 519,525 519,512 512,512 512,499")
W='rm-s-wall_built'
def wall(i,p,c=W,close=False,x=""): return f'<path id="{i}" class="{c}" data-layer="walls"{x} d="{P(p,close)}"/>'
def floor(i,d,l="floor-L0"): return f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}" d="{d}"/>'
out=[]
def g(i,n,items): out.append(f'<g id="{i}" data-name="{n}">\n'+"\n".join(items)+"\n</g>")
g("north-west-tunnels","North-west tunnels",[
 floor("floor-1",P(A+C1+B1[::-1],True)+" "+P(G,True)).replace(' d=',' fill-rule="evenodd" d='),
 floor("floor-2",P(pts("280,499 320,499 320,525 280,525"),True),"context"),
 floor("floor-3",P(pts("704,499 744,499 744,525 704,525"),True),"context"),
 wall("wall-t4e9f5",A),wall("wall-t729f0",B1),wall("wall-t627cc",C1),
 wall("wall-tddc9e",G,close=True,x=' data-pit="1"'),
 wall("ledge-1",[(765,778),(781,762)])])
g("round-hall","Round hall",[
 floor("floor-4",P(B2+C2[::-1],True)),
 wall("wall-t7ddd5",B2),wall("wall-tb95c8",C2),
 wall("wall-3",[(767,783),(770,780)]),wall("wall-4",[(781,769),(779,771)]),
 wall("wall-1",[(861,887),(876,902)]),wall("wall-2",[(887,861),(902,876)])])
CH=["878,893 884,893 890,900 890,1030 1018,1030 1018,1146 820,1146","820,1158 890,1158 890,1293",
 "902,1293 902,1158 1146,1158 1146,1286 1208,1286","893,878 893,884 902,895 902,1018 1018,1018 1018,948",
 "1030,948 1030,1146 1158,1146 1158,1274 1208,1274"]
g("southern-tunnels","Southern tunnels",[
 floor("floor-5",P(C3+B3[::-1],True)),
 wall("wall-t2b466",B3),wall("wall-te660a",C3)]+
 [wall(f"ledge-{k+2}",pts(s),"rm-s-water_edge") for k,s in enumerate(CH)])
g("entrance-hall","Entrance hall",[
 floor("floor-6",P(C4+B4[::-1],True)),
 floor("floor-7",P(pts("1267,1387 1293,1387 1293,1445 1267,1445"),True),"context").replace(" d=",' data-covered="no" d='),
 wall("wall-te2db5",B4),wall("wall-t048b5",C4),
 wall("ledge-t7ee48",[(1262,1269),(1262,1248)]),wall("ledge-ta9267",[(1298,1269),(1298,1248)])])
s=open("drawing.svg").read()
s=s[:s.index("</defs>")+7]+"\n"+"\n".join(out)+"\n</svg>\n"
open("out/drawing.svg","w").write(s)
