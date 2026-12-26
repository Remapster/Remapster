import json
p='out/review-delta.json'; d=json.load(open(p))
f=d['new'][1]; f['ids']=["tread.half0","tread.half1","tread.half2"]
f['text']=f['text'].replace("at y 1260, 1388 and 1516,","at y 1260, 1388 and 1516 (tread.half0, tread.half1, tread.half2, only in map.svg),")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a="I did not check this in 3D."; assert a in r
open('out/report.md','w').write(r.replace(a,"I looked from the way in two 3D views, one at each gate, and saw no way up either, but not from every side."))
