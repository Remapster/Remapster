p='out/decor.svg'; s=open(p).read()
def put(g,name,els):
    global s
    h=f'<g id="{g}" data-name="{name}">\n'; assert h+'</g>' in s
    s=s.replace(h,h+'\n'.join(els)+'\n')
D='data-layer="decorations" class="rm-s-decoration"'; L='data-layer="landmarks" class="rm-f-paper rm-s-building"'
m=[]
for n,x in(('port',820),('starboard',1230)):
    m+=[f'<circle id="chimney.{n}" {L} cx="{x}" cy="565" r="44"/>',f'<circle id="chimney.{n}.flue" data-layer="landmarks" class="rm-s-building" cx="{x}" cy="565" r="18"/>']
m+=[f'<path id="tarpaulin" {L} d="M960,387 L1090,387 L1090,466 L960,466 Z"/>',
 f'<path id="tarpaulin.seams" data-layer="landmarks" class="rm-s-decoration" d="M1025,387 L1025,466 M960,427 L1090,427"/>',
 f'<path id="hatch.fore" {D} d="M937,578 L1113,578 L1113,701 L937,701 Z M1025,578 L1025,701"/>']
for n,a,b in(('port',836,914),('starboard',1136,1214)):
    for i,y in enumerate((727,829,931,1033)):
        m.append(f'<path id="hatch.{n}.{i+1}" {D} d="M{a},{y} L{b},{y} L{b},{y+84} L{a},{y+84} Z"/>')
for n,a,b in(('port',820,923),('starboard',1127,1230)):
    for y in range(1184,1329,6):
        m.append(f'<path id="stair.{n}.{y}" data-layer="stairs" class="rm-s-stair" d="M{a},{y} L{b},{y}"/>')
for n,d,e in(('port','M923,1230 L923,1171 L957,1171','L935,1197 Z'),('starboard','M1127,1230 L1127,1171 L1093,1171','L1115,1197 Z')):
    m+=[f'<path id="stair-side.{n}" data-layer="decorations" class="rm-f-paper" d="{d} {e}"/>',f'<path id="stair-side.{n}.edge" {D} d="{d}"/>']
put('main-deck','Main Deck',m)
put('wheelhouse','Wheelhouse',[f'<path id="helm.plate" {D} d="M1009,1236 L1041,1236 L1050,1246 L1050,1321 L1000,1321 L1000,1246 Z"/>',
 f'<circle id="helm" {L} cx="1025" cy="1254" r="8"/>'])
open(p,'w').write(s)
import json
def l(i,t,x,y,ty,w,o): return dict(id=i,type=ty,anchor={"map":[x,y]},label=dict(text=w,offset=[0,0],align="center",valign="middle"),note=o)
json.dump({"units":"px","labels":[
 l('deck.main','',1025,898,'place','Main Deck','brief: "The pictures" and the area name in drawing.svg; the map has no game map'),
 l('deck.upper','',1025,1669,'place','Upper Deck','brief: "The pictures" and the area name in drawing.svg; the map has no game map'),
 l('cabin','',1025,1121,'building','Cabin','brief: handed on by the cartographer (cabin-door); stands at door _640, as the cabin itself lies under the upper deck'),
 l('wheelhouse','',1025,1392,'building','Wheelhouse','brief: "The pictures" and the area name in drawing.svg; the map has no game map')]},open('out/labels.json','w'),indent=1)
json.dump([
 {"id":"no-sea-drawn","for":["reviewer"],"text":"No water, waves or shore are drawn round the ship: remark no-sea asks for plain paper there. The water in the brief's table is left out on purpose.","applies_to":{"box":[64,64,1984,1984]}},
 {"id":"cabin-label-at-door","for":["reviewer"],"text":"The label Cabin stands on the main deck, just north of door _640, and not over the cabin: the cabin lies under the upper deck and the wheelhouse, where the name would read as one of theirs.","applies_to":{"box":[985,1100,1065,1192]}},
 {"id":"no-stairs-below-deck","for":["reviewer"],"text":"Not drawn: the flight in the cabin down to the Lower Deck and the three steps inside the wheelhouse (y 1332 to 1375). The first lies wholly under the upper deck, the second wholly inside a room (F-08).","applies_to":{"box":[923,1332,1127,1626]}},
 {"id":"hatches-walked-over","for":["reviewer"],"text":"The hatches on the main deck are flush with it and people walk over them, so they have an outline and no fill. The chimneys and the tarpaulin are walked round and have the paper colour.","applies_to":{"box":[823,564,1228,1126]}}
],open('out/handoff.json','w'),indent=1)
