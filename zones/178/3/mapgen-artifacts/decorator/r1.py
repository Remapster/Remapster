import re,json
dr=open('drawing.svg').read(); s=open('out/decor.svg').read()
for k,l in {'nw':'ledge-tb6adb','ne':'ledge-7','sw':'ledge-tea994','se':'ledge-tccf19'}.items():
    d=re.search(rf'id="{l}"[^>]* d="([^"]+)"',dr)[1]
    s,n=re.subn(rf'(id="water-channel-{k}"[^>]* d=")[^"]+',lambda m:m[1]+d,s); assert n==1
open('out/decor.svg','w').write(s)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='channel-waist']
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
t=t.replace('# Decor of 178/3, r0','# Decor of 178/3, r1').replace('There were no remarks and no findings.','There were no remarks and no findings for the decorator.\n\nChanged in r1: the floorplan now narrows each side channel in the middle, and the water follows the new line. The rest is as in r0.')
t=re.sub(r'- The sides of the channels:.*\n','',t)
open(p,'w').write(t)
