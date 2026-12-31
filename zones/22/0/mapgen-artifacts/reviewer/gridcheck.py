import json,re
fb=json.load(open('decorator.feedback.json'))['remarks'][3]['text']
rot={'Floor below':0,'Floor on the left':90,'Floor above':180,'Floor on the right':270}
want=[]
r=None
for m in re.finditer(r'(Floor below|Floor on the left|Floor above|Floor on the right)|([A-O]-\d+) \((\d+), (\d+)\) (\d), (\d+)( m)?',fb):
    if m[1]: r=rot[m[1]]
    else: want.append((m[2],int(m[3]),int(m[4]),int(m[5]),int(m[6]),r,bool(m[7])))
d=open('decor.svg').read()
print(len(want),len(re.findall('id="grid-',d)))
for i,w in enumerate(want,1):
    t=re.search(r'<use id="grid-%d" [^>]*>'%i,d)[0]
    k=int(re.search(r'grid-edge-(\d)',t)[1]);wd=float(re.search(r' width="([\d.]+)"',t)[1])
    ro=re.search(r'rotate\((\d+) ([\d.]+) ([\d.]+)\)',t); a=int(ro[1]) if ro else 0
    mi='scale(-1' in t
    x=float(re.search(r' x="([\d.]+)"',t)[1]);y=float(re.search(r' y="([\d.]+)"',t)[1]);h=float(re.search(r' height="([\d.]+)"',t)[1])
    ok=(k,wd,a,mi)==(w[3],w[4],w[5],w[6])
    print(i,w[0],'OK' if ok else ('BAD',(k,wd,a,mi),w),'rot',ro and (ro[2],ro[3]),'want',w[1:3],'foot',x+wd/2,y+h, 'cell in data')
