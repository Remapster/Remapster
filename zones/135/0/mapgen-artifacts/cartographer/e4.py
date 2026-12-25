import re,json
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<path id="wall-(45|16)"[^>]*/>\n','',s); assert n==2
open(p,'w').write(s)
r=open('out/report.md').read()
for a,b in (('The bridge behind it stays, with paler solid sides.','The way behind it is a roofed hall inside the castle that nobody reaches. It stays, with the dashed sides compose gives a covered way.'),
 ('but the four at the open ends of the blocked road and the bridge.','but the two at the open end of the blocked road.'),
 ('## Unsure\n\n','## Unsure\n\n- The hall behind the castle gate is marked as unreached, but compose does not make the dashed sides it draws itself any paler, as F-03 asks for a part nobody reaches.\n')):
    assert a in r,a; r=r.replace(a,b)
open('out/report.md','w').write(r)
h=json.load(open('out/handoff.json'))
h[0]['text']="Gone exit (table 2). The castle gate is a shut portcullis at x 526, so a built wall stands across it. Behind it lies a roofed hall inside the castle that nobody reaches: it stays, marked data-unreached, with the dashed sides compose gives a covered way (not made paler by compose). It is no exit and needs no exit label or arrow."
json.dump(h,open('out/handoff.json','w'),indent=1)
