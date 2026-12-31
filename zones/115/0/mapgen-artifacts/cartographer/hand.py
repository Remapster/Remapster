import json
p='out/handoff.json'; h=json.load(open(p))
i=next(k for k,e in enumerate(h) if e['id']=='pit')
box=h[i]['applies_to']
h[i]={"applies_to":box,"for":["decorator","reviewer"],"id":"pond","meant":True,
"text":"The hollow at (1120, 1216), wall-45, holds deep water: it is a pond and no pit (remark hollows-with-water, W-12). The decorator fills it with the pond colour, rm-f-pond (S-03), up to the line. The line has no mark on purpose, so compose no longer fills it brown, and it has no floor inside. This takes back what the older handoffs pit and pit-and-stones say about a dry pit there. The clearing behind it is reached by nobody, so its lines are paler, and it is drawn only as far as the game map hints at it. Three stone tables stand there, at about (1139, 1205), (1142, 1216) and (1138, 1227): landmarks for the decorator."}
h.append({"applies_to":{"box":[874,562,892,590]},"for":["reviewer"],"id":"spur-northeast","text":"The brief lists the strip at (886, 576) as out of reach. It is a spur of rock a few px wide along the wall, and it stays drawn as floor, as in the finished map. No remark names it."})
h.append({"applies_to":{"box":[787,650,812,669]},"for":["reviewer"],"id":"spur-west","text":"The brief lists the strip at (800, 661) as out of reach. It is a spur of rock a few px wide along the wall, and it stays drawn as floor, as in the finished map. No remark names it."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# West Sarutabaruta, map 115/0, round r0 (regeneration ticket)

There were no findings. One remark was new, and it is the only change to the drawing.

## The remarks

- **hollows-with-water**: done. The hollow at (1120, 1216) no longer has the mark of a pit, so compose does not fill it brown. Its line (wall-45) keeps its place and size, with no floor inside. The handoff now asks the decorator for the pond colour and takes back the dry pit. The group is called "Pond and Stone Tables" now. Until the decorator has filled it, the preview shows bare paper there.
- **balga-tunnel-ledge**: already in the drawing (ledge-101), unchanged.
- **northwest-nook-ledge**: already in the drawing (ledge-102), unchanged.
- **two-rocks-outlined**: already in the drawing (wall-90 and wall-91), unchanged.
- **horutoto-towers-no-floor**: already done, unchanged. The three towers have no floor, ring or stairs.

## What the checks report

- `reach`: exit z37g (Balga's Dais) and the clearing behind the pond cannot be reached. Both are meant, and the handoff says so.
- `drops`: the tall ones, from 3.1 yalms up, are all at the three towers, which are left out on purpose. The others are 2.8 yalms or less and short; I did not go through them one by one.
- `lint`: 15 loose ends. They are ledges that end in the open, the lines of the clearing, and bank and coast lines.
- Every unseen wall and drop in `stops.geojson` has a drawn line within 7 px, but for pieces of 2 px or less.

## Unsure

- I did not see the water in the pond myself: no picture shows it. I go by the remark and the brief, which has deep water there.
- Two spurs of rock at the edge of the field are still drawn as floor: G-5 at about (886, 576) and F-5 at about (800, 661). The brief lists both as out of reach. Each is a strip only a few px wide along the wall, and no remark names them. The wall could move in to close them.
- The coast is drawn by eye from the game map and can be a few px off.
""")
