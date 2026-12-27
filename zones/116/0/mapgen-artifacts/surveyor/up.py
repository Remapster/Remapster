import json
p='out/handoff.json'; h=json.load(open(p))
h=[x for x in h if x['id']!='sea-data-edge']
h.append({"id":"sea-data-edge","for":["cartographer","decorator","reviewer"],
"applies_to":{"box":[203,387,280,424]},
"text":"The sea in the pictures is only a strip in front of the south beach, inside this box. Its south side is a stepped, straight edge where the data ends, not a shore. No trim can show more of it. The game map draws the sea on to the west, south and east of the strip, so its extent there comes from the game map, and no line belongs on the stepped edge."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
a,b=s.split('## Remarks and findings',1)
b=b[b.index('## Unsure'):]
s=a+'''## Remarks and findings

No remarks and no open findings this round.

## This run

The regeneration ticket is about the names of waters and the reach of the drawn sea. Neither depends on the trims, so `trim.json` is unchanged. I ran the cover again, looked at both trims, the three towers and the gate close up, and previewed the wall lines. I found nothing to correct.

One entry is new in the handoff, `sea-data-edge`: the data holds only a strip of the sea, and its stepped south side is the end of the data, not a shore.

'''+b.rstrip()+'''
- `water-names.json`, which the ticket names, is not in this folder, so I did not check the places of the names.
'''
open(p,'w').write(s)
