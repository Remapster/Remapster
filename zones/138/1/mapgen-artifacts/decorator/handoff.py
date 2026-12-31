import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='west-side-ways-no-decor':
        e['text']="The two low side ways beside the west gate are not on this map: the low floor they belong to is left out (low-floor-left-out, E-11). Only the short walls at x 732 stay. There are no stairs, name or arrow. The game map still draws the side ways: a known difference."
h.insert(0,{"id":"one-stair-line-each","for":["reviewer"],"applies_to":{"box":[780,845,830,1140]},
"text":"The two stairs at F-7 and F-9 have one stair line each, at x 798, as stairs-end-at-wall asks: only the upper piece, from the wall at x 794 to about x 799, can be walked. The single line is no leftover. West of the wall nothing is drawn; the game map and the original 161/1 still show the low floor there."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
