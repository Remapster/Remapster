import re
s=open('out/drawing.svg').read()
get=lambda i: re.search(r'<path id="%s".*?/>'%re.escape(i),s).group(0)
P=lambda t:[tuple(map(int,p.split(','))) for p in t.split()]
D=lambda ps:' L'.join('%d,%d'%p for p in ps)
# wall vertices where a shore joins mid-segment: (a, b) -> new points between
ins={((1066,1050),(1060,1056)):[(1063,1053)],((1072,1077),(1081,1074)):[(1075,1076)],
     ((1132,1011),(1142,1001)):[(1134,1009),(1137,1006)],((1130,995),(1124,997)):[(1127,996)]}
def grow(el):
    pts=P(re.search(r' d="M(.*?)"',el).group(1).replace(' Z','').replace('L',''))
    closed=' Z"' in el; out=[]
    for k,p in enumerate(pts):
        out.append(p)
        q=pts[(k+1)%len(pts)] if closed or k+1<len(pts) else None
        out+=ins.get((p,q),[]) or ins.get((q,p),[])[::-1]
    return out
for i in ('wall-t56eee','wall-t49e02','wall-tbb460'):
    e=get(i); s=s.replace(e,re.sub(r' d=".*?"',' d="M%s"'%D(grow(e)),e))
shores={'a1':P("947,1034 941,1036 932,1035 928,1038 926,1043 926,1049"),
 'a2':P("950,1045 944,1047 939,1050 935,1052"),
 'b1':P("1060,1056 1062,1062 1062,1068 1066,1072 1066,1077"),
 'b2':P("1063,1053 1069,1054 1074,1057 1077,1062 1077,1070 1075,1076"),
 'c1':P("1119,1000 1121,1004 1126,1006 1131,1008 1134,1009"),
 'c2':P("1127,996 1132,998 1135,1002 1137,1006")}
f=grow(get('floor-1')); n=len(f)
def run(a,b):   # along the outline from a to b
    i,j=f.index(a),f.index(b); return f[i:j+1] if i<=j else f[i:]+f[:j+1]
def shore(k,a): # from the end a
    l=shores[k]; return l if l[0]==a else l[::-1]
nw=run((947,1034),(926,1049))+shore('a1',(926,1049))[1:-1]
main=run((935,1052),(1066,1077))+shore('b1',(1066,1077))[1:-1]+run((1060,1056),(950,1045))+shore('a2',(950,1045))[1:-1]
mid=run((1075,1076),(1134,1009))+shore('c1',(1134,1009))[1:-1]+run((1119,1000),(1063,1053))+shore('b2',(1063,1053))[1:-1]
ne=run((1137,1006),(1127,996))+shore('c2',(1127,996))[1:-1]
fl='<path id="%s" class="rm-f-floor_field" data-layer="floor-L0" d="M%s Z"/>'
s=s.replace(get('floor-1'),'\n'.join(fl%(i,D(p)) for i,p in zip(('floor-1','floor-5','floor-6','floor-7'),(main,nw,mid,ne))))
new='\n'.join('<path id="wall-%d" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="M%s"/>'%(8+k,D(l)) for k,l in enumerate(shores.values()))
s=s.replace(get('wall-5'),get('wall-5')+'\n'+new)
open('out/drawing.svg','w').write(s)
