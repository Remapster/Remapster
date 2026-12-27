import re,subprocess,sys
s=open('out/drawing.svg').read();g=s[s.index('id="ruins"'):];g=g[:g.index('</g>')]
def H(pts):
    o=subprocess.run([sys.executable,'measure.py','at',*[str(v) for p in pts for v in p]],capture_output=True,text=True).stdout
    return o
for i,d in re.findall(r'id="(wall-[^"]+)".*? d="([^"]+)"',g):
    P=[tuple(map(int,p)) for p in re.findall(r'(\d+),(\d+)',d)]
    for a,b in zip(P,P[1:]):
        v=a[0]==b[0]
        # extend 6 px past both ends; best of 3 parallel lines
        print(i,a,b)
        for k in (-1,0,1):
            q=[(a[0]+k*v,a[1]+k*(not v)),(b[0]+k*v,b[1]+k*(not v))]
            o=subprocess.run([sys.executable,'measure.py','line',*[str(x) for p in q for x in p]],capture_output=True,text=True).stdout
            print('  ',k,' | '.join(re.sub(r'\s+',' ',l.split('floor')[1])[:75] for l in o.splitlines()[1:] if 'floor' in l and float(re.search(r'([\d.]+) yalm ',l)[1])>1.5))
