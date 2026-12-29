import json
p='scratch/draw.py'; s=open(p).read()
s=s.replace("west=P('977,1072 983,1066 983,1058 978,1053","west=P('987,1061 983,1057 978,1053")
s=s.replace("987,1061 985,1070 977,1072'); w_far=P('978,1084","987,1061'); w_far=P('985,1070 977,1072 978,1084")
s=s.replace(" W('ledge-2',P('983,1060 987,1061')),\n","")
open(p,'w').write(s)
E=lambda i,f,t,b,**k:dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
dr=['decorator','reviewer']; r=['reviewer']
json.dump([
E('chasm-pits',dr,'The four chasms are pits (data-pit), 16 to 24 yalm deep, not water. The game map leaves them open into the rock; each is closed here where the chasm narrows in the rock, because a pit needs a closed outline. The chasm goes on behind that line. walkable.geojson counts the first part of the bottoms as floor; no way down or back up was found, so they are not drawn as floor or as holes.',[976,1026,1116,1134]),
E('passages-open',dr,'The ways to 129/15 and 129/17 are drawn open, with a short way past each. The game map closes both, and in the 3D view of the zone a rock face stands across each. The brief lists both as doors, and a door that opens is an opening. If they never open, take out the two context floors and close the walls at x 896 and x 1088.',[860,915,1124,1004]),
E('shelf-west-1',dr,'Shelf about 2 yalm below the cave floor, beside the west chasm. People can only drop onto it.',[1001,1044,1015,1062],meant=True),
E('shelf-west-2',dr,'Shelf about 4 yalm below the cave floor, beside the west chasm. People can only drop onto it.',[1000,1062,1015,1075],meant=True),
E('shelf-east-1',dr,'Shelf about 4 yalm below the cave floor, beside the east chasm. People can only drop onto it.',[1033,1036,1049,1052],meant=True),
E('shelf-east-2',dr,'Shelf about 2 yalm below the cave floor, beside the east chasm. People can only drop onto it.',[1032,1051,1048,1067],meant=True),
E('shelf-east-3',dr,'Shelf about 3.5 yalm below the cave floor, between the east chasm and the rock.',[1059,1040,1073,1055],meant=True),
E('shelf-south',dr,'Shelf about 4 yalm below the cave floor, along the south chasm. A crack 1 to 2 px wide in it is left out.',[1036,1093,1074,1117],meant=True),
E('shelf-left-out',r,'A shelf 3 to 5 px wide between the west chasm and the rock is left out: two lines there ran into one blot.',[976,1058,988,1073]),
E('hollow-northeast',dr,'The dark patch is a hollow about 4 yalm deep that people can walk into from the northwest. It has a ledge on its steep sides only, so the ledge ends open at 1111,1010. The game map does not draw it.',[1108,1003,1123,1020]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: 129/16, round r0

No remarks and no findings to answer.

## Drawn
- The cave as natural floor with natural walls, from the texture and height maps. The traced lines were straightened and joined; missing walls in the north way, the west way and the east stub were added.
- The four chasms as pits, each closed where it narrows in the rock.
- Ledges round the shelves beside the chasms, 2 to 4 yalm down, and on the steep sides of the hollow in the northeast way.
- A short way past each of the two passages.

## Left out on purpose
- The far parts of the chasms and the four rock pillars: the game map has none of them.
- A narrow shelf west of the west chasm, a crack in the south shelf, small rocks, and a small nook on the north side of the west way.

## Unsure
- **Passages.** They are drawn open because the brief lists doors there. The game map and the 3D view show rock across both.
- **Chasms.** The data counts part of the bottoms as floor. I found no way down or up, but could not prove there is none. If people do walk there, they are holes, not pits.
- **Shelves.** The game map draws none of them. They follow the rule for drops, but add many lines in a small space.
''')
