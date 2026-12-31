import re,json
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s" [^>]*? d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%i,'',s); assert n==1,i
W='class="rm-s-wall_built" data-layer="walls"'
sub('L1174,986 L1174,998 L1142,998 L1142,1005','L1176,986 L1176,998 L1142,998 L1142,1005') if 0 else None
f=re.search(r'<path id="floor-1" [^>]*>',s)[0]
assert f.count('L1174,986 L1174,998')==1
s=s.replace(f,f.replace('L1174,986 L1174,998','L1176,986 L1176,998'))
sub('L1142,986 L1174,986"/>','L1142,986 L1176,986"/>'); sub('L1142,998 L1174,998"/>','L1142,998 L1176,998"/>')
drop('floor-13'); drop('wall-30')
r={x['id']:x for x in json.load(open('cartographer.feedback.json'))['remarks']}['tower-ledges-in-holes']['text']
out=[]
for i in (4,5,6,7):
    d=re.search(r'wall-%d: (M.*?Z)'%i,r)[1]; setd('wall-%d'%i,d)
    pts=re.findall(r'(M|L|A24,24 0 0 1 )(\d+,\d+)',d)
    P=[q for _,q in pts]; n=len(P); k=0
    # a ledge: circle point, two front points, circle point (the last L wraps to the M point)
    for a in range(n):
        if pts[(a+1)%n][0]=='L' and pts[(a+2)%n][0]=='L' and pts[a][0][0]=='A':
            c1,f1,f2,c2=[P[(a+j)%n] for j in range(4)]
            k+=1
            out.append(f'<path id="tower-ledge-floor-{i-3}-{k}" class="rm-f-floor_built" data-layer="floor-L0" d="M{c1} A24,24 0 0 1 {c2} L{f2} L{f1} Z"/>')
            out.append(f'<path id="tower-ledge-wall-{i-3}-{k}" {W} d="M{c1} A24,24 0 0 1 {c2}"/>')
    assert k==3,(i,k)
for n,(a,b) in enumerate([(842,854),(874,886),(1098,1110),(1130,1142)],1):
    out.append(f'<path id="grille-walk-{n}" {W} d="M998,{a} L998,{b}"/>')
def add(g,L):
    global s
    s,n=re.subn(r'(<g id="%s".*?)(</g>)'%g,lambda m:m[1]+'\n'.join(L)+'\n'+m[2],s,1,re.S); assert n==1
add('ring',out)
add('middle-room',[f'<path id="grille-middle-room" {W} d="M986,986 L986,998"/>'])
add('east-ways',[f'<path id="grille-east-gate" {W} d="M1176,986 L1176,998"/>'])
open(p,'w').write(s)
