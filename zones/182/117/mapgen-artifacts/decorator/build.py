import re
p='out/decor.svg'; s=open(p).read()
def group(g,items):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>\n).*?(</g>)'%g,lambda m:m[1]+''.join(i+'\n' for i in items)+m[2],s,flags=re.S); assert n==1
def st(i,lines): return f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="'+' '.join(f'M{a},{b} L{c},{d}' for a,b,c,d in lines)+'"/>'
def br(i,x,y): return f'<circle id="brazier-{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="3"/>'
S={'tree':(44,52,22,50),'bush-3':(32,25,16,23)}
def use(i,k,x,y,f=1):
    w,h,a,b=[round(v*f,1) for v in S[k]]
    return f'<use id="{i}" data-layer="decorations" href="#rm-{k}" x="{x-a:g}" y="{y-b:g}" width="{w:g}" height="{h:g}"/>'
group('terrace',[br(1,1001,980),br(2,1039,980),br(3,1001,1059),br(4,1039,1059)])
group('stairway',[st('stairs-stairway',[(1008,y,1032,y) for y in range(1100,1214,5)])])
group('lower-court',[
 st('stairs-west',[(818,1272,818,1296),(813,1272,813,1296),(808,1272,808,1287),(803,1272,803,1284)]),
 st('stairs-east',[(1222,1272,1222,1296),(1227,1272,1227,1296),(1232,1281,1232,1296),(1237,1285,1237,1296)]),
 st('stairs-south',[(1008,1485,1032,1485),(1008,1490,1032,1490),(1008,1495,1026,1495),(1008,1500,1020,1500)]),
 br(5,1001,1284),br(6,1039,1284),
 use('tree-west','tree',911,1367,1.05),use('bush-west-1','bush-3',933,1406),use('bush-west-2','bush-3',902,1389,.9),
 use('tree-east-1','tree',1138,1367),use('tree-east-2','tree',1101,1403,.9)])
open(p,'w').write(s)
