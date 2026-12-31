import json,re
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id']=='landmark.ulhaba-signal-tower':
        l['anchor']={'map':[1144,840]}; l['label']['offset']=[168,-85]; l['leader']['points']=[[85,-85]]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
s=open('preview/map.svg').read()
pts=[]
for u in re.findall(r'<use[^>]*wood-bush[^>]*>',s):
    g=lambda k:float(re.search(rf'\b{k}="([-\d.]+)"',u)[1])*4
    pts.append((g('x')+g('width')/2,g('y')+g('height')/2))
for l in open('out/decor.svg'):
    m=re.search(r'id="(thicket-\d+)".* d="([^"]*)"',l)
    if m:
        c=[tuple(map(float,q)) for q in re.findall(r'([\d.]+),([\d.]+)',m[2])]
        X,Y=zip(*c)
        n=sum(min(X)<=a<=max(X) and min(Y)<=b<=max(Y) for a,b in pts)
        if n!=1: print(m[1],n,(min(X),min(Y),max(X),max(Y)))
