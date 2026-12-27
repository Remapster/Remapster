import re
p='out/drawing.svg'; s=open(p).read()
def drop(i):
    global s
    s,n=re.subn(r'<(?:path|polygon|polyline) id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
R=[('north-room','North room','floor-10','wall-t325bb','wall-t9aa8d',
 [(1126,854),(1126,794),(1078,794),(1078,778),(1034,778),(1034,822),(1078,822),(1078,806)],[(1114,854),(1114,806),(1078,806)]),
('east-room','East room','floor-13','wall-te20b1','wall-t7f1bb',
 [(1194,1190),(1254,1190),(1254,1142),(1270,1142),(1270,1098),(1226,1098),(1226,1142),(1242,1142)],[(1194,1178),(1242,1178),(1242,1142)]),
('south-room','South room','floor-16','wall-td6554','wall-t6017d',
 [(858,1258),(858,1318),(906,1318),(906,1334),(950,1334),(950,1290),(906,1290),(906,1306)],[(870,1258),(870,1306),(906,1306)])]
out=''
for g,n,f,a,b,A,B in R:
    for i in(f,a,b): drop(i)
    q=lambda P:' '.join('%d,%d'%x for x in P)
    out+=f'<g id="{g}" data-name="{n}">\n<polygon id="{f}" data-layer="floor-L0" class="rm-f-floor_built" points="{q(A+B[::-1][1:])}"/>\n'
    for i,P in((a,A),(b,B)):
        out+=f'<polyline id="{i}" data-layer="walls" class="rm-s-wall_built" points="{q(P)}"/>\n'
    out+='</g>\n'
s=s.replace('</svg>',out+'</svg>'); open(p,'w').write(s)
