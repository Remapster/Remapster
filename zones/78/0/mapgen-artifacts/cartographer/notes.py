import json,re
h=[]
isl=[(766,981,883,1100),(867,769,1031,1000),(458,920,622,1151),(931,1185,1159,1320),(714,641,944,774),(588,728,718,927),(1217,931,1415,1023),(545,1147,743,1279),(1132,993,1223,1192),(737,1275,935,1405)]
for i,b in enumerate(sorted(isl,key=lambda b:-b[0])):
    h.append(dict(id=f"island-{i+1}",text="Meant: this chamber is reached only by the drop out of the tunnel above it, so its ledge closes the drawn floor.",applies_to=dict(box=list(b)),meant=True))
lips=[]
for f in json.load(open('stops.geojson'))['features']:
    c=f['geometry']['coordinates'];xs=[p[0] for p in c];ys=[p[1] for p in c]
    m=[round((min(xs)+max(xs))/2),round((min(ys)+max(ys))/2)];d=f['properties']['down_to'];lips.append((m,d))
    h.append(dict(id=f"drop-{m[0]}-{m[1]}",**{"for":["decorator","reviewer"]},text=f"One-way drop of about 6 yalms from the tunnel into the chamber, down to the {d}. The ledge line across the tunnel mouth needs its red arrow (E-09), a small one: the tunnel is about 8 px wide.",applies_to=dict(box=[m[0]-8,m[1]-8,m[0]+8,m[1]+8])))
h+=[
dict(id="cage-steps",**{"for":["decorator","reviewer"]},text="The 18 rounded shapes on the walls of the nine upper chambers and the four bays of the last one (F-8, F-9, G-9) are raised rock, about 2 to 3 yalms high, that the data gives no way onto. They have a full outline and bare paper inside by F-05, although the brief lists them as floor nobody walks. A wooden cage tower stands on each: without a landmark there the shapes make little sense.",applies_to=dict(box=[440,620,1600,1420])),
dict(id="gates",**{"for":["editor","decorator","reviewer"]},text="Ten gates, doors _260 to _269, stand across the only way, each at the pinch between a tunnel and a small cross-shaped chamber. I drew them open (E-01, R-07) at their true width of about 3 px. People walk through them to get on, so the ground behind is floor with walls, not rooms (R-01). The data does not say when they open or whether they work one way only; an editor may want a marker.",applies_to=dict(box=[440,620,1600,1420])),
dict(id="tunnel-steps",**{"for":["decorator","reviewer"]},text="In the bend beyond each cross-shaped chamber the tunnel floor goes down in a few low, rounded rock steps. People walk up and down them, so they have no ledge. The barrier data is red there; that is meant.",applies_to=dict(box=[440,620,1600,1420])),
dict(id="exit-tunnel",**{"for":["decorator","reviewer"]},text="The map's floor ends at the exit to Caedarva Mire. The piece past it follows the rock tunnel in the picture, which bends east at its end.",applies_to=dict(box=[1565,1088,1594,1126]))]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, round r0: Hazhalm Testing Grounds (78/0)

There was no feedback and there were no findings. The game has no map here, so shapes come from the texture map, the height map and the floor data.

## What I drew
- One chain: the entrance tunnel and ten chambers, natural ground and natural walls throughout.
- The outline follows the rock seen from above, about 1 px inside its rim, simplified. Traced lines near it lend it their ids; many were joined into one line, so some ids are gone.
- A ledge across each of the ten tunnel mouths, where the way drops about 6 yalms.
- The ten gates as openings of true width. The ground behind them is floor and not a room, as the way leads through.
- The exit to Caedarva Mire open, with a short way on past it.

## Left out or changed on purpose
- The short square traced corners at the cage towers: they are the tower, not a wall.
- No line at the low rock steps in the tunnel bends.
- The raised steps under the cage towers, and the four bays of the last chamber, are bare paper with an outline (F-05), not floor as the brief's table has them.

## Unsure
- Whether F-05 or the brief's "floor nobody walks" should count for those raised steps.
- Whether the gates open one way only, and whether they need a marker.
- Whether a player can climb back up at a tunnel mouth; the data says no.
""")
