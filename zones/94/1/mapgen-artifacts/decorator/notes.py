import json
json.dump([{"id":"F011","reply":"fixed","text":"The link is now two shapes. culinarians-link has only the paper fill; I moved its west end by about 3 px, under the west house, so that no water shows between them. culinarians-link-sides has the two long sides and nothing along the houses. Each side is a closed path that runs there and back: compose moves the open ends of a line onto the middle of the house's outline, and there the corners came out dark again. At zoom 16 there is one evenly pale line on each shared side and no dark corner. Both have data-unreached; the two houses are unchanged.","changed":["culinarians-link","culinarians-link-sides"]}],open('out/replies.json','w'),indent=2)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='guild-houses-unreached':
        e['text']+=" Since F011 the link is a paper fill (culinarians-link) and its two long sides (culinarians-link-sides). Each side is a closed path that runs there and back on purpose: compose pulls open ends onto the houses' outlines, which makes dark corners."
h.append({"id":"blacktea-south-end-open","for":["reviewer"],"applies_to":{"box":[1290,1500,1385,1605]},"text":"The south end of the Blacktea River is open on purpose, as the remark blacktea-south-end-open asks: the line at y 1587 (bank.blacktea-end) and the rounded end of the water are gone. The water stops at the edge of the data, y 1568, between the ends of the cartographer's two banks, and compose fades it out there. The remark is newer than F006, which asked for the closed end, and goes before it."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read(); i=r.index('## Drawn')
r="""# Decorator, map 94/1, regeneration run of 2026-12-31, r0

Changed in this round:
- F011, fixed: the link between the two houses of the Culinarians' Guild has lines only on its two long sides. Each side it shares with a house shows one pale line, with no dark corners.
- blacktea-south-end-open (the cartographer's remark, handed on to me): the line that closed the Blacktea River at y 1587 is gone. The two banks end apart and the water fades out between them.

My three remarks were carried out in the last run. I looked at them again, and they still hold:
- pond-green-water: all three waters have the greener colour of ponds.
- river-name-on-water: Blacktea River lies on the river at (1281, 1355), turned by 94 degrees, on one line.
- guild-houses-unreached: both houses and the link have paler lines. No walkway is drawn.

All other shapes and all labels are as they were.

"""+r[i:]
r=r.rstrip('\n')+"\n- Blacktea River: it now ends at y 1568, where this map's data stops. The game map draws it further south, to about y 1700. I did not see 94/2, so whether both maps end the river alike is not checked.\n"
open('out/report.md','w').write(r)
