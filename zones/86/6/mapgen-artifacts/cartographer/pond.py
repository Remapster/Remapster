import re
f="out/drawing.svg"; t=open(f).read()
def pts(i): return re.search(r'id="%s"[^>]* d="M([^"Z]*)'%i,t).group(1).replace(' L',' ').split()
def put(i,p,close=False):
    global t
    t=re.sub(r'(id="%s"[^>]* d=")[^"]*'%i, lambda m:m.group(1)+"M"+" L".join(p)+(" Z" if close else ""), t)
def ins(p,after,new): k=p.index(after); return p[:k+1]+[new]+p[k+1:]
A,B1,B2,D,C1,C2=[pts("wall-t"+x) for x in ("cedcf","7445a","6b67d","6efc6","b4042","66fe9")]
B1=ins(ins(B1,"968,1002","971,1004"),"973,1006","974,1013")
C1=ins(C1,"980,993","983,994")
N="971,1004 976,1001 981,997 983,994".split()
S="974,1013 988,1013 992,1011 995,1005 997,999".split()
put("wall-t7445a",B1); put("wall-tb4042",C1)
# north piece: A, B1 to the pond, north shore, C1 back
put("floor-1", A+B1[:B1.index(N[0])]+N+C1[:C1.index(N[-1])][::-1], True)
# south piece: B1 from the pond, B2, D, C2 back to the pond, south shore
south=B1[B1.index(S[0]):]+B2[1:]+D+C2[1:][::-1]+S[1:-1][::-1]
add=[f'<path id="floor-6" class="rm-f-floor_field" data-layer="floor-L0" d="M{" L".join(south)} Z"/>']
sh=[f'<path id="wall-{n}" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="M{" L".join(p)}"/>' for n,p in (("1",N),("2",S))]
t=t.replace('<path id="floor-2"',add[0]+'\n<path id="floor-2"',1).replace('</g>\n</svg>',"\n".join(sh)+'\n</g>\n</svg>')
open(f,"w").write(t)
pond=N+C1[C1.index(N[-1])+1:]+[S[-1]]+S[::-1][1:]+["973,1006"]
print("pond M"+" L".join(pond)+" Z")
