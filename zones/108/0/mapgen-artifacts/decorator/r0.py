import re,json
S=json.load(open('style/stencils.json'))
f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def st(i,n,x,y,s=1,m=False,layer='decorations'):
    w,h=S[n]['size_px'];a,b=S[n]['anchor_px']
    t=f' transform="translate({f(2*x)} 0) scale(-1 1)"' if m else ''
    return f'<use id="{i}" data-layer="{layer}" href="#rm-{n}" x="{f(x-a*s)}" y="{f(y-b*s)}" width="{f(w*s)}" height="{f(h*s)}"{t}/>'
chain=lambda i,p:f'<polyline id="{i}" class="rm-s-detail" data-layer="decorations" data-chain="crystal-chain" points="{p}"/>'
new={
 'crag-of-dem':st('crag-of-dem','crag',1200,954,layer='landmarks'),
 'crag-line-w':None,'crag-line-e':None,
 'crag-ridge':chain('crag-chain','1280,882 1324,880'),
 'crystal-ridge':chain('crystal-chain','1502,660 1487,687 1468,708 1447,749'),
 'rock-7':st('rock-7','rock',929,671,.95,True)}
for i,(x,y,s,m) in enumerate([(967,674,.73,0),(1001,668,.82,1),(802,892,.77,0),(1318,840,.75,1),(1354,878,.81,0),(1344,919,.73,1)],1):
    new[f'tree-{i}']=st(f'tree-{i}','tree-bare-3',x,y,s,m)
s=open('out/decor.svg').read()
for k,v in new.items():
    s,n=re.subn(rf'<\w+ id="{k}"[^>]*/>\n',lambda _:v+'\n' if v else '',s)
    print(k,n)
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json'))
for l in d['labels']:
    if l['id']=='landmark.crag-of-dem':
        l['label']['offset']=[278,150]; l['leader']['points']=[[160,150]]
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False); open('out/labels.json','a').write('\n')
