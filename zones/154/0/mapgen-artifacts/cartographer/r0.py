import json
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep('data-layer="context" d="M754,1224 L754,1231 L761,1246 L764,1264 L788,1264 L787,1248 L783,1236 L782,1224 Z"',
    'data-layer="context" data-covered="no" d="M754,1224 L754,1231 L761,1246 L764,1262 L764,1277 L791,1277 L793,1264 L787,1248 L783,1236 L782,1224 Z"')
rep('data-layer="context" d="M1349,626','data-layer="context" data-covered="no" d="M1349,626')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='short-exits':
        e['text']="The cave runs on past both zone lines in the data. At the south exit the drawing goes on about 53 px, as far as the game map draws it; at the east exit about 40 px, since the game map has none (E-02)."
h.append({"id":"exits-solid","for":["decorator","reviewer"],"applies_to":{"box":[700,1224,800,1304]},"text":"Both ways past the exits have data-covered=\"no\" on purpose, so their walls go on solid and fade. compose had dashed them for the rock above, but that rock lies over the whole cave, and the game map draws the south way open like the rest. The east way, box 1349 626 1388 659, is the same."})
h.append({"id":"no-holes","for":["decorator","reviewer"],"applies_to":{"box":[840,840,960,930]},"text":"The map has no hole or pit (W-11, W-12). The dark basin here is the pond: its bed lies in the data and the game map fills it green."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
