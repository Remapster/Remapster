import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has what the ticket asks: the hall, the south rooms, the way to the glacier and the outer bends are gone, and each of the nine corridors runs to its portal, has its coloured wave and fades out behind it. The three groups of rooms keep their true shapes and measured doorways, and stand apart as the remarks want. No findings."
d['coverage']['I-9']="two south corridors, white wave at (1120, 1136), purple at (1184, 1136), solid sides that fade out behind; the outer bend is gone; clean"
d['remarks']={
"surveyor:only-the-floor-players-reach":"followed: the texture shows only the three groups of rooms and their corridors up to the nine portals",
"cartographer:corridors-fade-behind-portals":"followed: floor and walls end at the nine portal lines, the 48 px pieces behind them fade out, all else named is left off, the doorways stay",
"decorator:portal-waves":"followed: nine waves in the right colours at the given places, unscaled, those at I-7, G-8 and I-8 turned; ring, name and arrow are gone",
"reviewer:corridors-fade-behind-portals":"followed: checked against it, and what is left off is not raised"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review 0 of the run for ticket #1078, map 9/9

No findings. The map has what the ticket asks: no floor behind the coloured portals but the fading pieces, and a wave across each of the nine corridors.

## Routes

- North rooms (H-7): from the red portal through the doorway to the small room, on to the long room and out by its two east doorways to the purple and the white portal (I-7). Clear.
- West rooms (G-8): from the blue portal to the small room, north to the long room and by its two doorways to the purple and the white portal (G-7). Clear.
- East rooms (I-8): from the green portal to the small room, south to the long room and by its two doorways to the white and the purple portal (I-9). Clear.
- Between the three groups there is no way on this map. The remarks want it so; reach lists six exits for this reason, and the cartographer's handoffs name them.

## Unsure of

- Nothing on the map says where a portal leads, or that the groups join by way of other maps. The remark portal-waves wants no name or mark.
- The colours of the waves were checked against the remark only: the game map and the pictures here show no portals.
- The title says Map #13, the brief says Remapster map 16. The number comes from zone.json, which is not in this folder, so it was not checked.
- The game map still prints the hall, the south rooms and the way to Beaucedine Glacier. Leaving them off is Bev's reading of Akaden's words.
""")
s=json.load(open('stops.geojson'))
for f in s['features']: print(f['properties'],str(f['geometry']['coordinates'])[:120])
