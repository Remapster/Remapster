import json
p='out/handoff.json'; h=json.load(open(p))
e=[x for x in h if x['id']=='nyzul-isle-name'][0]
e['text']="Nyzul Isle in H-3 is the only name the game map prints besides the title. It stands under the title there and names the whole map, not a spot in the open land. The remarks staging-point-name and nyzul-isle-at-the-stair say that it stays."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
a="If mapgen's title takes it in, that label would be there twice; the remarks say it stays."
assert a in s
open(p,'w').write(s.replace(a,"The remarks say it stays, so it does, also if mapgen's title should name it too."))
