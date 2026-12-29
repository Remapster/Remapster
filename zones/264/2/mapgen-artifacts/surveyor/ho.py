import json
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
C=["cartographer"];R=["reviewer"];CR=C+R
json.dump([
h("bank-tops",CR,"The green tops, 6 to 10 yalms over the paths, are marked as not floor; the brief and walkable.geojson still count them as floor, about 57% of the area. Why: all four doors stand on the paths, and no stairs, path or bridge to the tops was found. The bank sides measured are sheer or have stretches of 45 to 50 degrees, just inside the data's limit of 50, so the data joins the tops to the paths. Not proven: nobody tried it in the game. Draw the floor of the paths only, unless an editor says otherwise.",[186,205,316,303]),
h("brief-passages",CR,"The brief's passages at a height of about 8 to 10 yalms lie on the bank tops: no way on, leave the bank closed there. The passages people use are the ones at the doors at -0.3: _7by west at px (876, 984), _7bl south at px (908, 1208), _7bj south at px (1100, 1080).",[186,205,316,303]),
h("mouths-south",C,"The preview's wall lines close these two passages with a V that points south, past the edge of the data. Open them. The first is door _7bl.",[222,297,232,306]),
h("mouth-7bj",C,"The same V at door _7bj: open it.",[270,266,280,274]),
h("dens",C,"Two round dens, dead ends, have gaps in their wall lines. Their sides are high banks all round: follow the edge of the brown ground in the texture. This is the east one.",[237,271,249,285]),
h("den-west",C,"The west den: as in dens, gaps in the wall line where the bank is closed.",[187,288,204,300]),
h("hollow-tree",CR,"A huge hollow tree people walk into from the west. Its trunk is cut, which leaves the white ring in the picture: that ring is trunk, not missing floor. The floor inside climbs to about 9 yalms at the back and is counted as floor.",[235,288,248,300]),
h("tree-mounds",C,"The ring of roots with green in its middle is the foot of a great tree standing in the clearing; its trunk is cut. People walk round it.",[222,244,230,252]),
h("tree-mound-west",C,"The same kind of tree foot as in tree-mounds.",[205,289,212,296]),
h("rocks",C,"Boulders at the path edges stay in the picture and hide most of the 1.8% of path floor that does not show.",[204,214,292,281]),
h("removed-shapes",R,"The game map draws only a faint wood here, with no paths, so no single shape of it can be matched. The trim removes the tree crowns, trunks, high roots and fallen logs; the two patches in the cover at px (1120, 947) and px (969, 1177) are a fallen log on a bank and the trunk of the hollow tree.",[186,205,316,303]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, 264/2 Yorcia Weald [U], r0

One trim, `forest`: sunken paths and clearings between banks. No remarks and no findings to answer.

## What it does

- Cuts everything more than 2 yalms over the floor: crowns, trunks, arching roots.
- Keeps the ground itself, because the cut would take the bank tops away in patches. The hollow tree is one object with its ground, so only the bank round it is kept.
- Marks the bank tops as not floor, with the roots and logs on them (six boxes, laid round the floor inside the hollow tree, which stays floor).

## Cover

Passes narrowly: 98.2% of the target, 98.0% of all floor.

**The pass depends on the bank tops being no floor.** That takes out 57% of what the data calls floor. The same cut without that mark, measured before the last bank was kept, showed 97.8% of the target and 94.4% of all floor, and failed. The tops do show in the pictures.

## Unsure of

- **Can people climb the banks?** I think not: the doors are all on the paths, no way up was found, and the sides measured are sheer or have stretches of 45 to 50 degrees. The data allows slopes up to 50 degrees and has not tested what is really reached (`reach` is off). The sides of the arena in the north-east are the likeliest place to be wrong. If the tops are floor, the `notfloor` boxes go and the logs and roots there need trims.
- The height where floor ends and bank begins, 4.5 yalms, is my choice. It sets where the wall line lies on a slope.
- Tracing is left at its defaults. The lines have gaps at the two round dens and close two passages in the south; the handoff names them.
""")
