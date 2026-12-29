import json,re
def segs(m):
    s=open(f'maps/{m}/drawing.svg').read();o=[]
    for e in re.findall(r'<path[^>]*data-layer="walls"[^>]*>',s):
        i=re.search(r'id="([^"]*)',e)[1]
        for sub in re.split(r'(?=M)',re.search(r'\sd="([^"]*)',e)[1]):
            n=[float(a) for a in re.findall(r'-?\d+\.?\d*',sub)];p=list(zip(n[::2],n[1::2]))
            if 'Z' in sub:p.append(p[0])
            o+=[(i,a,b) for a,b in zip(p,p[1:])]
    return o
for q in json.load(open('passages.json'))['passages']:
    for m,(x,y) in q['px'].items():
        for i,a,b in segs(m):
            # segment entering the 10 px square core of the way
            if max(a[0],b[0])>x-5 and min(a[0],b[0])<x+5 and max(a[1],b[1])>y-5 and min(a[1],b[1])<y+5: print('HIT',m,(x,y),i,a,b)
        if not re.search('context',open(f'maps/{m}/drawing.svg').read()): print('noctx',m)
print('done')
