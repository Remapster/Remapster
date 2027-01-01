import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map now names the way into Dynamis beside its spot in the south tunnel, as the remark asks. Hall, west ramp, both tunnels and both exits are clear and agree with the data and the game map. No findings."
d['remarks']={"decorator:dynamis-name":"followed"}
d['coverage']['H-10']="the south tunnel's walls are whole, its end fades out open and the arrow to Sealion's Den starts past it; clean"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 26/3

No findings. All nine cells were looked at again. The name "Dynamis - Tavnazia" is there as the remark dynamis-name asks: small and pale, beside (1035, 1113), 12 px clear of the tunnel's wall.

## Routes

- Phomiuna Aqueducts to the hall, by I-6, I-7, H-7, H-8: open all the way, also at the door _0q1. Nothing raised.
- The hall to Sealion's Den, by H-8, H-9, H-10: open all the way, name and arrow at the end. Nothing raised.
- The hall to the way into Dynamis, by H-8, H-9: the name stands beside the spot. Nothing raised.
- The hall to map 26/2, by the west ramp in H-8 to G-8 and G-9: the ramp starts in the north, crosses the planks and ends open in the south-west. Nothing raised.

## Unsure of

- The Dynamis name stands outside the tunnel's east wall, with no mark or leader at the spot itself. The remark asks for no more, but a player may not see at once that the way in is inside the tunnel.
- The terrace (22 yalms) has nearly the tone of the hall floor (10 yalms). One step of tone is 15 yalms here, so this is no finding. The cartographer can set the three heights if the editors want the climb to show.
- The passage to 26/2 is drawn about 4 yalms wide, as the brief measures it. The game map leaves a wider gap there.
- Sealion's Den: arrow and name stand at the south end of the tunnel (v 1280), not at the zone line of the brief (v 1158). Floor and game map go on to that end, so I agree with the roles.
""")
