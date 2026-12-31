import json,re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
sub('L818,1426 L807,1432 L800,1432 L800,1444 L811,1444','L818,1426 L807,1432 L800,1432 L798,1438 L800,1444 L811,1444')
sub('L818,1426 L807,1432 L800,1432"','L818,1426 L807,1432 L800,1432 L798,1438 L800,1444"')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
e=[x for x in h if x['id']=='dead-end-south'][0]
e['for']=['decorator','reviewer','editor']
e['text']="The tunnel south of the south hall is closed by a wall line at x 800, where its ground ends (tunnel-end-f11). It is no exit: no arrow, no name. In the 3D view a barricade of overturned mine carts and crates lies across the tunnel at about (834,1406), and nobody gets past it. The tunnel behind it is drawn in full strength, as before. For the editor: should the way end at the barricade instead, with a line there?"
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
