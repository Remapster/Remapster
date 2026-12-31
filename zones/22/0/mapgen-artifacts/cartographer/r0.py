import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub('d="M553,720 L553,742"','d="M553,720 L553,783"')
sub('<path id="wall-4" class="rm-s-wall_built" data-layer="walls" d="M553,749 L553,780"/>\n','')
sub('d="M618,810 L618,838 L623,838"','d="M618,810 L618,838"')
sub('d="M631,838 L650,838"','d="M618,838 L650,838"')
sub(' data-unreached="1"','')
# small gaps are plain floor (W-12)
boxes=[]
for w in ('wall-1','wall-15','wall-18','wall-21'):
    m=re.search(r'<path id="%s"[^>]* d="([^"]*)"/>\n'%w,s)
    pts={tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',m[1])}
    s=s.replace(m[0],''); hit=0
    for sp in re.findall(r'M[^MZ]*Z',s):
        q={tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',sp)}
        if q==pts: s=s.replace(' '+sp,'').replace(sp,''); hit+=1
    print(w,hit)
open(p,'w').write(s)
