import json
p='out/handoff.json'; H=json.load(open(p))
for h in H:
    if h['id']=='city-outline':
        h['text']=h['text'].replace(' The nation heading and crest are left out (P-01).','')
    if h['id']=='ridge-hills':
        h['id']='ridge-rocks'
        h['text']="The two rocks have no hill signs: no-hills-on-open-ground took them away. The game map's two hills here are the rocks themselves, too small to hold a sign."
H+=[{"id":"banner-place","for":["reviewer"],"applies_to":{"box":[144,323,624,709]},
 "text":"The banner stands at full size, close to where the game map has it. svgq.py banner lists four places nearer to the gate, but they lie wholly or partly south of E-5, and banner-san-doria asks for A-2 to E-5. This is the nearest listed place in that area; its box ends 5 px below row 5, the crest itself inside it."},
 {"id":"trees-at-road-edges","for":["reviewer"],"applies_to":{"box":[1150,1060,1204,1116]},
 "text":"trees-off-the-roads names three trees and wants the others left as they are. tree-30 at (1180, 1090) still touches the edge of road-6 with its left crown; the road reads unbroken beside it. L-07 would have it a few px further east."}]
json.dump(H,open(p,'w'),indent=2,ensure_ascii=False)
