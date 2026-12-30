import json,re
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<g id="room-376".*?</g>\n','',s,flags=re.S); assert n==1
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
i=[e['id'] for e in h].index('cellar-dashed')
h[i]={"applies_to":{"box":[1028,1060,1122,1090]},"for":["decorator","reviewer"],"id":"cellar-not-drawn","meant":True,
"text":"Room 376, the cellar under the Audience Chamber and the west corridor, is left out on purpose, as the remark cellar-left-out asks. Nothing takes its place. The brief and rooms.geojson still list the room: draw no outline, stairs or label for it."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
