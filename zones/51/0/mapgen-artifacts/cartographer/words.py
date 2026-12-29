import json,re
b=lambda *x:{"box":list(x)}
D,R=["decorator","reviewer"],["reviewer"]
H=[
dict(id="broad-ways",**{"for":D},text="Drawn anew for cartographer:broad-ways. Floor is now only the ways, hollows and pockets; all other land is plain, with no ledge in it. The walls follow the banks, about 2 yalms high. Where the ground is level, the line stands at the dense hedge that closes the way in the 3D, close to where the game map has its edge, so a wall with no drop beside it is meant."),
dict(id="walkable-land",**{"for":["surveyor","reviewer"]},text="walkable.geojson still counts the wooded land beside the ways as walked floor, since the trims leave out bushes and trees. It is closed here on purpose. All 18 harvesting points of the brief lie on the drawn ways and none on the closed land."),
dict(id="further-ways",**{"for":D},text="Four pieces are not on the game map or are joined differently: the sunken way from (715, 1455) by (800, 1540) to (710, 1640), the way from (850, 1510) up to the pond at (880, 1427), the way from (1490, 947) to the eastern watchtower, and the two pockets at tunnel mouths (tunnel-pocket, mamook-clearing)."),
dict(id="mamook-clearing",**{"for":D},applies_to=b(550,1640,730,1762),meant=True,text="The clearing at the Mamook exit z1fu is reached from its tunnel. ledge-1, 1.2 to 2 yalms high, parts it from the lower hollow to the north: too high to climb, but people can probably drop down it. A red arrow at about (706, 1656) pointing north would fit if the editors agree; nobody tried it in the game."),
dict(id="tunnel-pocket",**{"for":D},applies_to=b(786,1172,860,1276),meant=True,text="The hollow at the Aydeewa Subterrane exit z1fg has steep banks all round and is reached only through its tunnel. The game map does not draw it."),
dict(id="closed-clearing",**{"for":R},applies_to=b(805,1090,890,1168),text="Open ground without trees, but behind banks too steep to walk on every side, so it is left as plain land (H-03)."),
dict(id="islet",**{"for":R},applies_to=b(1115,1530,1380,1865),meant=True,text="Hazklah Islet has no way on foot. Only its hollow is floor, as on the game map. The doors _1f1 and _1f2 stand at rocks, so nothing is opened for them."),
dict(id="coast",**{"for":D},text="The coast is unchanged. It comes from the game map and swings round the ground of the data where that reaches past it. The far shores end where the sea of the game map fades out; those ends are free on purpose. The sea goes on their water side."),
dict(id="sea-inlet",**{"for":["decorator"]},applies_to=b(620,700,690,850),text="The bay on the northwest shore is real: the data has the sea there, further east than on the game map."),
dict(id="tunnels",**{"for":D},text="The 14 tunnels are covered ways up to their zone line and fade out a little way behind it, unchanged. They now run under plain land, and each mouth opens into a way or pocket."),
dict(id="towers",**{"for":D},text="The three octagons are the watchtowers, for a landmark each: Giwahb (784, 591), Ghuluf (432, 1010) and the eastern one (1616, 944), the only one with a door, on its west side. The door _1f0 itself is in the inner wall; the opening is in the outer outline in front of it. The islands inside the two western ones are the towers."),
dict(id="signal-tower",**{"for":["decorator"]},applies_to=b(1396,1190,1420,1216),text="Judenah Signal Tower stands here, now on plain land outside the ways, as on the game map. It needs its landmark; the tunnel z1f0 runs beside it."),
dict(id="ponds",**{"for":["decorator"]},text="Four ponds are cut out of the floor and have no edge of their own, at (979, 1392), (880, 1427), (1263, 1011) and (1199, 908). The wall runs round their far side. They need their water and its edge."),
dict(id="land-for-woods",**{"for":["decorator"]},text="The plain land between the ways is dense wood in the 3D, and the game map has its hills and trees there. The room that the old ledges took is free now."),
dict(id="arches",**{"for":D},text="The ruin arches are left out, as on the game map; the ground runs on under them."),
dict(id="tone",**{"for":R},text="The heights of the tone are set anew: main floor 22, highest 52 yalms. With the 14 of the last run (F012) the northern ways came out paler than the bare land. The closed high ground F012 compared them with is no floor any more."),
]
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
s=open('out/drawing.svg').read(); ids=[]
for i,d in re.findall(r'<path id="([^"]+)"[^>]* d="([^"]+)"',s):
    if any(1500<=int(x)<=1660 and 800<=int(y)<=910 for x,y in re.findall(r'(\d+),(\d+)',d)): ids.append(i)
print(ids)
json.dump([dict(id="F014",reply="fixed",text="The rectangle is gone. The high ground south of the Al Zahbi road is no floor any more, since the whole map is drawn anew for cartographer:broad-ways: the road has its two walls, and the land between it and the hollow of the eastern watchtower is plain. wall-250 and wall-282 are out.",changed=ids)],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Wajaom Woodlands, map 51/0, round r0

## Changed

- **cartographer:broad-ways**: the floor and all inner walls are drawn anew. Only the ways, hollows and pockets are floor, with closed walls. All other land is plain and has no ledges. The ways of the game map were the guide.
- **F014**: fixed. The land south of the Al Zahbi road is plain now, so the rectangle is gone.
- **Tone**: main floor 22, highest 52 yalms. With the 14 of the last run the northern ways were paler than the bare land.

Coast, tunnels, watchtowers and pond outlines are as before.

## How the edges were found

- The ways are sunken: mostly a bank of about 2 yalms runs along them. The walls follow it.
- In some places the ground beside a way is level. The 3D shows a dense hedge there in the places looked at, and the picture with its trees shows woods beyond it. The line stands at the hedge or, where that is loose, about where the game map has its edge.
- The split was worked out by a script from the banks, the tree cover, the game map and points set by hand, then checked on the pictures.
- Check: all 18 harvesting points of the brief lie on the drawn ways, none on the closed land.

## More than the game map shows

- The sunken way from (715, 1455) by (800, 1540) to (710, 1640), and its branch to the pond at (880, 1427). The game map has only two pockets of it.
- The way from the middle to the eastern watchtower goes through.
- The pockets at the tunnels z1fg (830, 1230) and z1fu (665, 1700).

## Left out on purpose

- The wooded high ground and the narrow strips beside the ways, though walkable.geojson counts them as floor.
- The clearing at (845, 1125): open, but steep banks shut it off on every side.
- The tops of the ruin arches.
- Openings for the doors _1f1 and _1f2, which stand at rocks.

## Checks

- `svgq.py reach`: 14 of 16 exits are joined. z1fg and z1fu are pockets reached from their tunnels.
- `svgq.py lint`: 8 loose ends, all on the far shores and meant.
- `measure.py drops` lists about 1600 drops with no line, as the closed land has none now. They were not gone through one by one.
- walls.svg was not in the folder this time, so no traced line could be compared.
- The style of Bhaflau Thickets 52/1 was not looked at: it is not in the folder. Its description in the remark was followed.

## Unsure

- Whether the hedges really stop people. They look closed, but the data has no wall for them and nobody tried it in the game. The least certain edges, on level ground: west of (1150, 960), south of Giwahb Watchtower, west of (530, 1450) and at (1030, 1580).
- Whether people can drop from the Mamook clearing over ledge-1 into the hollow north of it. A red arrow is left to the decorator and the editors.
""")
