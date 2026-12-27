import re
s=open('map.svg').read()
i=s.index('<g id="shading.gen.tone">'); print(re.sub(r'd="[^"]{80,}"','d=..',re.sub(r'base64,[^"]+','..',s[i:i+200000]))[:1500])
t=re.search(r'<path id="tone.L0.b0"[^>]*>',s).group(0)
print(t[-200:])
for sub in re.search(r' d="([^"]*)"',t).group(1).split('M')[1:]:
    p=[tuple(float(v)*4 for v in q) for q in re.findall(r'([\d.]+),([\d.]+)',sub)]
    xs,ys=zip(*p); print(len(p),[round(v) for v in (min(xs),min(ys),max(xs),max(ys))])
