import json
p='out/decor.svg'; s=open(p).read()
S='data-layer="stairs" class="rm-s-stair"'; e=[]
e+=[f'<path id="stair.cabin.{y}" {S} d="M974,{y} L1076,{y}"/>' for y in range(1435,1556,6)]
e+=[f'<path id="stair.cabin-west.{x}" {S} d="M{x},1563 L{x},1626"/>' for x in range(926,975,6)]
e+=[f'<path id="stair.cabin-east.{x}" {S} d="M{x},1563 L{x},1626"/>' for x in range(1076,1125,6)]
h='<g id="cabin" data-name="Cabin">\n'; assert h+'</g>' in s
open(p,'w').write(s.replace(h,h+'\n'.join(e)+'\n'))
ids=[x.split('"')[1] for x in e]
json.dump([{"id":"F002","reply":"fixed","text":"The three flights of the stairwell are drawn as thin stair lines inside the dashed outline: level lines on the wide flight (x 974 to 1076, y 1435 to 1555), upright lines on the west flight (x 926 to 974) and the east flight (x 1076 to 1124), both y 1563 to 1626. The landing between them stays plain and the outline is as it was. 220/101 is not in my sandbox, so I matched its place and style from the finding's text only.","changed":ids}],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; d=json.load(open(p))
for i,x in enumerate(d):
    if x['id']=='no-stairs-below-deck':
        d[i]={"id":"wheelhouse-steps-left-out","for":["reviewer"],"text":"Not drawn: the three steps inside the wheelhouse (y 1332 to 1375). They lie wholly inside a room (F-08).","applies_to":{"box":[923,1332,1127,1376]}}
d.append({"id":"stairwell-under-deck","for":["reviewer"],"text":"The stair lines inside the dashed outline are the way from the cabin down to the Lower Deck, one storey below the wheelhouse whose solid outline crosses them. They are drawn on purpose, for F002.","applies_to":{"box":[923,1432,1127,1626]}})
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; r=open(p).read()
a=r.index('- The way down to the Lower Deck'); b=r.index('- The crate and two')
r=r[:a]+"- The way down to the Lower Deck has no label: the brief lists no exit for it, and E-04 says that nothing on a map says which map a passage leads to.\n- The stairwell lies under the wheelhouse, so the wheelhouse's solid outline crosses its stair lines.\n"+r[b:]
r=r.replace('round r0','rounds r0 and r1').replace('## What I drew','## Findings (r1)\n- **F002**: fixed. The stairs from the cabin down to the Lower Deck are drawn inside the dashed outline: one wide flight, a plain landing, and a flight to each side.\n\n## What I drew',1)
open(p,'w').write(r)
