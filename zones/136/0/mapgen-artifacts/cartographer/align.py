import re,json
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
g=lambda i:re.search(rf'id="{i}"[^>]* d="([^"]+)"',s).group(1)
f=g('floor-1'); subs=re.findall(r'M[^M]+',f); new=f
for i,st in ((1,(1223,848)),(2,(935,1328))):
    hit=[r for r in subs if re.match(rf'M{st[0]},{st[1]}\b',r)]
    assert len(hit)==1,hit
    print(hit[0]); new=new.replace(hit[0].rstrip(),g(f'wall-{i}'))
s=s.replace(f,new); open(p,'w',encoding='utf-8',newline='').write(s)
r=json.load(open('out/replies.json'))
r[0]['text']=r[0]['text'].replace('and floor-1 has its hole there as before.','and floor-1 has its hole there. At wall-1 and wall-2 the edge of that hole ran up to about 1 px beside the line; it now lies exactly on it.')
r[0]['changed'].append('floor-1'); json.dump(r,open('out/replies.json','w'),indent=2)
