import json
p='out/review-delta.json'; d=json.load(open(p))
f=d['new'][2]
f['text']=f['text'].replace("The other nine hexagons have the same two railings in the texture.","measure.py drops --trim halls lists these edges, 2.2 yalms down, with no line near, in the other hexagons as well.")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("I looked at the first 57 or so of the 580 lines, not at all of them.","The halls trim lists 34, which include the ramp sides raised above. Of the 580 lines for both trims I read only the first 57 or so.")
open('out/report.md','w').write(r)
