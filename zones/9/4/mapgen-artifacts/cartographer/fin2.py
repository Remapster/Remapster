import json
p='out/handoff.json'; h=json.load(open(p))
i=[e['id'] for e in h].index('lift-rooms-closed-doorways')
h.insert(i+1,{"id":"lift-rooms-false-shadow","for":["reviewer"],"applies_to":{"box":[830,960,1218,1214]},
"text":"compose lays a soft drop shadow inside the west, east and south lift rooms along the three walls that are now closed. It seems to take the shaft bottoms (-19 to -20 yalms) for the rooms' floor. The cage floor is at -16, level with the necks, so there is no drop there. The drawing has no way to switch it off: it is for compose or the surveyor's heights."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("## Unsure\n\n","## Unsure\n\n- In the preview compose lays a faint drop shadow inside the three rooms along the newly closed walls, seemingly because the height map shows the shaft bottoms there and not the cage floor at -16 yalms. There is no drop. I found no way to switch it off in the drawing; the handoff names it for the reviewer (lift-rooms-false-shadow).\n")
open(p,'w').write(s)
