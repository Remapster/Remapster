import re,json
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
blk="L978,672 L984,672 L986,663 L998,663 L1000,672 L1006,672 L1011,659"
sub('d="M913,749 A80,80 0 1 1 1071,749 L1070,753', 'd="M913,749 A80,80 0 0 1 973,659 '+blk+' A80,80 0 0 1 1071,749 L1070,753')
i=s.index('id="floor-3"'); e=s.index(' Z"/>',i)+2
s=s[:e]+' M976,781 L982,781 L982,815 L976,814 Z M1002,781 L1008,781 L1008,814 L1002,815 Z'+s[e:]
sub('d="M966,660 A80,80 0 0 1 1018,660 L1018,671','d="M966,660 A80,80 0 0 1 973,659 '+blk+' A80,80 0 0 1 1018,660 L1018,671')
sub('d="M976,781 L976,814"','d="M976,781 L982,781 L982,815 L976,814 Z"')
sub('d="M1008,781 L1008,814"','d="M1002,781 L1008,781 L1008,814 L1002,815 Z"')
for w in('wall-1','wall-3'): s,n=re.subn(r'<path id="%s" [^>]*/>\n'%w,'',s); assert n==1
sub('<path id="ledge-tec48e"','<path id="wall-12" data-layer="walls" class="rm-s-wall_built" d="M973,659 '+blk+'"/>\n<path id="ledge-tec48e"')
open(p,'w').write(s)
h=json.load(open('out/handoff.json')); H={x['id']:x for x in h}
H['arena-kept']['for']=['decorator','reviewer']
H['arena-kept']['text']="The arena belongs to this map now (F001) and the new data has it. Checked against both trims: ring wall, terrace, ramps, bridges, middle platform and corridors lie where the drawing has them. svgq reach calls the arena, its north corridor and the two channels islands, because the only way in is the fall through the trap door; that is no mistake."
H['way-to-map-2']['applies_to']['box']=[980,540,1004,660]
H['way-to-map-2']['text']="The passage to 99/2 lies at (992, 574). The line across the corridor at y 588 is a drop of 6 yalm, from 61.8 down to 55.8, one way to the north. As the remark north-way-fade asks, floor-2 now runs from y 576 to y 544 and joins the end of floor-1, so the sides go on and fade."
H['way-under-trap-room']['text']="The dashed lines in the trap room are the lower corridor from the arena, floor 55.8 yalm, which runs on under the room (72.8) to the foot of the trap door _2r8. The brief lists the drop there, 17 yalm. No drawn way joins the halls and the arena, as people fall through the door (by the data, not tried in the game)."
h+=[
{"id":"arena-channels","for":["decorator","reviewer"],"text":"The two channels south of the middle platform are water by the brief (Hollows with water, W-12), though the pictures show dark, dry ground. wall-t15382 and wall-2 are now closed outlines and floor-3 has a hole in each. Decorator: please fill both with rm-f-pond. They are only about 0.7 yalm deeper than the ground beside them; the 7.3 yalm in the brief is measured from the tops of the fire stands in them. The outlines keep the thin rm-s-water_edge they had.","applies_to":{"box":[974,779,1010,817]}},
{"id":"terrace-blocks","for":["decorator","reviewer"],"text":"wall-12 is new against the original: rock blocks with the wall between them, about 5 yalm straight up from the terrace floor, at its north end. Nobody gets onto them, so there is bare paper inside (F-05). The brief lists changed objects at this place. The thin strip of floor behind the middle part is the corridor below.","applies_to":{"box":[971,655,1013,674]}},
{"id":"side-houses-overhang","for":["decorator","reviewer"],"text":"The six side houses widen upwards. The drawn line is their foot, where people on the ground are stopped; the rim in the upper trim stands up to 7 px further in, at 72 yalm. So measure.py drops lists 16 yalm drops just off the line there. The line stays at the foot.","applies_to":{"box":[908,746,1076,818]}},
{"id":"unseen-wall-one-side","for":["decorator"],"text":"By the data an unseen wall along the bridge to the west side platform stops people from the north-west only. The bridge edge is drawn there. I would add no arrow: ramps lead back up in the same arena (E-09).","applies_to":{"box":[967,756,976,765]}}]
json.dump(h,open('out/handoff.json','w'),indent=2); 
