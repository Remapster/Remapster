import json
p='out/handoff.json'; h=json.load(open(p))
gone={'loops-not-in-data','three-open-doors','loops-measured'}
h=[x for x in h if x['id'] not in gone]
for x in h:
    if x['id']=='no-holes-or-pits':
        x['text']=x['text'].replace("The ticket names holes and pits: this map has none in its data.","This map has no holes or pits in its data.")
new=[
{"id":"behind-the-portals","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[209,209,303.5,300]},"text":
"By remark only-the-floor-players-reach the trim takes away all that lies behind the three coloured portals: the ends of the north, east and west corridors and the two square rooms behind each. The game map draws them, with three long rooms and three corridor loops; all of that is left off on purpose, so its absence is no gap. The loops were never in this map's own data. The earlier notes on the loops, their measures and the three doors to them are withdrawn. The round hall, the south rooms and the way to Beaucedine Glacier are unchanged."},
{"id":"corridors-end-at-portals","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[232,232,280,267.5]},"text":
"The pictures and wall lines end at the portals, open, with no line across. In px: north (red) at y 928, corridor x 979-1005; east (green) at x 1120, corridor y 979-1005; west (blue) at x 928, corridor y 1043-1069. Two wall lines stop 6 px short of their portal, the north side of the east corridor at x 1114 and the south side of the west corridor at x 934: the real walls run on, so draw them to 1120 and 928. The pictures are empty behind the portals: the short pieces that fade out there have no ground in them, but in the data the corridor runs on straight, at the same width and height 0, for about 38 px more, to a doorway."},
]
json.dump(new+h,open(p,'w'),indent=2,ensure_ascii=False)
