import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='no-east-flight':
        e['text']="The decor differs from that of the original 220/0 here on purpose: the cabin stairs have no east flight, as the remark west-flight asks. In 3D a parapet closes the landing on its east side."
h=[e for e in h if e['id']!='west-flight-treads']
h.append({"id":"west-flight-treads","for":["reviewer"],"applies_to":{"box":[923,1563,981,1626]},
"text":"The treads of the west flight stand at x 938 to 980, not from x 926 as before. The floor heights in the data are 2.93 up to about x 936 and rise in four steps to 4.0 at about x 981, so x 923 to 936 is the flat second landing of the remark west-flight and stays plain floor. The steps north from that landing lie under the cabin floor (7.2) and are not drawn here."})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 46/0, r0

- **west-flight**: done. The wide stairs were right already. The treads of the west flight now stand where the floor climbs, x 938 to 980: the two at x 926 and 932 lay on the flat second landing and are out, and one at x 980 is new. There are none in the east.
- **no-sea**: kept. No water, waves or shore; the paper round the ship is plain.
- **four-labels**: kept. Main Deck, Upper Deck, Cabin and Wheelhouse are unchanged and clear of lines.

Nothing else was changed.

## Unsure

- The steps that go north from the second landing lie under the cabin floor, so they are not drawn here. They belong to the Lower Deck, 46/101; its drawing is not in this sandbox, so whether its treads match is not checked.
- The note of the label Cabin, which the map does not show, names the door _640 of the original; here that door is _1a0. The label itself is right.
""")
