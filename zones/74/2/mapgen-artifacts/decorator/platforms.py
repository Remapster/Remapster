import re,json
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'<(?:rect|circle) id="[a-z-]+\.(?:platform|disc|pillar-\d)"[^>]*/>\n','',s)
assert n==14,n
for g,x,y in [('northwest-hall',896,896),('northeast-hall',1152,896),('southwest-hall',896,1152),('southeast-hall',1152,1152),('crossing',1024,1024)]:
    s,k=re.subn(r'(<g id="%s"[^>]*>\n)'%g, lambda m:m[1]+f'<use id="{g}.teleporter" href="#rm-teleporter-aht-urhgan" data-layer="landmarks" x="{x-10}" y="{y-10}" width="20" height="20"/>\n',s)
    assert k==1
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"platform-stencil-drawn","for":["reviewer"],"applies_to":{"box":[882,882,1166,1166]},
"text":"The remark platform-stencil: all five teleporter platforms are the stencil teleporter-aht-urhgan at 20 by 20 px (its own size is 24), upright. This replaces the square, disc and corner posts that F001 asked for. The stencil has a pillar at each corner, so the four platforms in the halls now show pillars too, though the real ones there have only slim columns; that is meant. The sixteen wide columns of F002 are unchanged."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
