import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='burrows-dashed']
M=[("D-6",544,832,"SE","z2xm"),("F-5",720,688,"NE","z2x8"),("F-7",800,832,"SW",""),("E-8",672,992,"SW",""),("G-7",912,848,"NW","z2xa"),("G-7",928,928,"NW",""),("G-8",896,1024,"SW","z2xg"),("H-8",992,960,"NE","z2xe"),("H-8",1024,1024,"SW",""),("H-8",1056,992,"SE",""),("H-6",1072,720,"SE",""),("I-7",1136,848,"NE","z2xc"),("I-9",1152,1120,"SE",""),("J-8",1248,992,"NE",""),("I-10",1200,1264,"SE","z2xi")]
far={"z2x8","z2xa","z2xc","z2xi"}
def way(x,y,d,e):
    o=28 if e in far or (x,y)==(1072,720) else 20
    return (x+(o if 'E' in d else -o), y+(o if 'S' in d else -o))
full={"NE":"north-east","NW":"north-west","SE":"south-east","SW":"south-west"}
t="; ".join(f"middle ({x}, {y}), way in ({way(x,y,d,e)[0]}, {way(x,y,d,e)[1]}), opens {full[d]}"+(f", exit {e}" if e else "") for c,x,y,d,e in M)
h.insert(1,{"id":"mounds-open-floor","for":["decorator","reviewer"],"text":"By the remark burrows-taken-out the fifteen mounds are open floor now: no dashed burrows, no arches, nothing drawn in their place. Each gets its hill and door from the decorator. Measured from the heights and the burrows, in px: "+t+". Each burrow has only this one way in. The seven exits lie at the far, closed end, but people go in at the door, so the names and arrows of these exits belong to the door. Hill and door stay clear of the ruins and ledges beside them. Where your own feedback lists another place, that counts."})
h.insert(2,{"id":"plateau-one-way","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[480,540,830,795]},"text":"By the remark plateau-ledge-whole the edge of the north-west plateau (ledge-t40f9c) runs whole from rock wall to rock wall. People can drop down it anywhere and never get up, so it needs a red arrow pointing down across it (E-09), for instance at (746, 750), pointing south. The exits z2x6 (Beaucedine Glacier) and z2x8 (The Eldieme Necropolis) lie on the plateau. svgq reach calls them cut off from the others: that is so in the game, people come up only through those two zones."})
h.insert(3,{"id":"terrace-gaps-closed","for":["decorator","reviewer"],"applies_to":{"box":[680,584,890,916]},"text":"Four more ledge gaps are closed by W-05: in ledge-tffff2 at (715, 621), in ledge-t2d929 at (846, 725), in ledge-ta2d24 at (846, 852) and (779, 909). The heights there are those of the gaps tried out for plateau-ledge-whole, almost number for number, with a sharp edge. Nobody has tried these four in the game. The ledges now run on to where the ground gets smooth. The terrace of ledge-t2d929 and ledge-ta2d24 has its way up between (846, 758) and (847, 809), where the road runs, and round the west end at (744, 910); that of ledge-tffff2 is open north of (751, 586) and west of (682, 622)."})
for e in h:
    if e['id']=='landmarks-left': e['text']=e['text'].replace("the small stone rings on some mounds; ","")
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Batallia Downs, 105/0, round r0 of the regeneration

The drawing goes on from the last run. Only the mounds and the ledges in the north-west changed.

## The remarks
- burrows-taken-out: done. The fifteen burrows (floor-11 to floor-25, with their dashed walls) and the arches ledge-1 to ledge-15 are out. The ground there is open floor. The handoff `mounds-open-floor` gives the decorator the middle of each mound, its way in and the side it opens to. The three tunnels in the rock stay dashed.
- plateau-ledge-whole: done with the points of the remark. The four ledges are one line, ledge-t40f9c, from wall-1 to wall-2.

## Changed beyond the remarks
- W-05 now allows a gap in a ledge only where the ground slopes smoothly. Four more gaps failed that: in ledge-tffff2 (F-5), ledge-t2d929 (G-5) and two in ledge-ta2d24 (F-7). Their heights are nearly the same as in the gaps Remy tried out. They are closed.
- These ledges also run on to where the ground gets smooth, and ledge-t2d929 to the rock wall in the north.

## The ticket
- Trees, hills and doors, exit names, entrance signs and the banner are the decorator's. Nothing in the drawing had to change for them.

## Checks
- svgq reach: the exits to Beaucedine Glacier and to The Eldieme Necropolis on the plateau are cut off from the rest, as is the island. That is meant: I followed the heights up from the downs at slopes of 40, 50 and 55 degrees, and none led onto the plateau.
- svgq lint: the loose ends are the free ends of ruins and ledges.
- svgq drops: the tallest are the burrows under the mounds, which the pictures show cut open. They are not drawn any more, so they stay in the list. I did not go through the rest of the list again.

## Unsure
- The four gaps closed by W-05 were measured, not tried in the game.
- Where the cave at K-7 leads.
- The far coast, for which there is only the game map.
''')
