import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='tower-shafts-holes': x.pop('meant')
for n,cx,cy in (('nw',896,832),('ne',1088,832),('sw',896,1152),('se',1088,1152)):
    h.append({"id":f"tower-ledges-{n}","for":["reviewer"],"meant":True,"applies_to":{"box":[cx-26,cy-26,cx+26,cy+26]},"text":"The three ledges in this round hole stand alone on purpose: see tower-shafts-holes."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
