import json
P='out/handoff.json'; h=json.load(open(P)); by={e['id']:e for e in h}
by['psoxja-arrows']['text']=("Remark psoxja-one-arrow: each of the six Pso'Xja exits has one straight arrow from its tower to its label and no leader. The arrows cross walls and terraces on purpose, and this goes before E-05, N-11 and the earlier finding F001. "
 "New in this run: the far cliffs (wall-20 to wall-31) ran through the names of the north, middle and east towers and under the arrowheads of the middle and south towers. These four names and arrows moved into free ground, so their angles, lengths and heads are no longer those of the remark glacier-tower-stencil; the gaps are. The northwest and southwest ones are as before. The middle and east arrows are now 345 and 308 px long, more than the about 270 px that psoxja-one-arrow names as tried: no nearer free place was found.")
by['psoxja-arrows']['applies_to']['box']=[520,620,1410,1465]
by['psoxja-signs']['text']=("E-12: mapgen draws the signs at the six towers, and F012 says the finished map has them. The decorator's preview shows names and arrows in their place. The remarks psoxja-one-arrow and glacier-tower-stencil ask for arrows, so they stay in labels.json. Please look at the finished map: names and arrows of these six should not show beside the signs. If both show, an editor has to say which holds.")
by['psoxja-signs']['applies_to']['box']=[520,620,1410,1465]
by['psoxja-map-numbers']['applies_to']['box']=[520,620,1410,1465]
h=[e for e in h if e['id'] not in('psoxja-label-grid-lines','dynamis-name-place')]
h.append({"id":"dynamis-name-place","for":["reviewer"],"text":"Remark dynamis-name: the name Dynamis - Beaucedine stands below the way at F-11, type door, on one line, with a straight leader to the middle of the way at (801,1361). The remark gives (800,1356); the dot is 5 px lower to keep clear of the wall. The way is about 10 px wide, and no free place for the name was found nearer. The leader crosses one wall, the way's south side. 134/0 takes its drawing from this map: there this name should not be taken over, as that map is Dynamis - Beaucedine itself.","applies_to":{"box":[685,1350,918,1504]}})
json.dump(h,open(P,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, decorator, 111/0, r0

Changed in this run
- Feedback dynamis-name: "Dynamis - Beaucedine" is on the map, small and pale (type door). It stands below the way at F-11 with a leader to the way, because nothing nearer had room for it.
- The cartographer's new far cliffs ran through three Pso'Xja names (north, middle and east tower) and under two arrowheads (middle and south). I moved these four names and their arrows to free ground:
  - north and middle: side by side above the cliffs, at G-5 to H-5
  - south and east: side by side below the cliffs, at I-11 to K-11

Where this departs from the feedback
- dynamis-name says nothing else needs to change, and glacier-tower-stencil says the arrows' angles and heads stay. Both were written before the cliffs were drawn. psoxja-one-arrow wants the names clear of walls and no head on a line, so I followed that.
- The middle and east arrows are 345 and 308 px long; psoxja-one-arrow speaks of about 270 px as tried.

Unchanged
- decor.svg: the sea and the six towers. The three hollows stay dry (dry-hollows-no-water).
- The northwest and southwest Pso'Xja names, the four other exits and the sea's name.
- F002 and F003: kept. F001 holds only in part, as before: the middle tower's arrow starts at the tower, but it is long and crosses terraces.

Checks
- Leaders and decor-check: OK.
- Labels: 11 of 12 pass. Sea of Shu'Meyo is left as it was: its box is 0.3 px from the coast line.

Unsure
- The finished map should show tower numbers (E-12) in place of the six names and arrows. My preview does not show those, so it has to be looked at there.
- The two pairs of Pso'Xja names stand close: about 20 px apart in the north, 10 px in the south. The arrows tell them apart.
- One-way drops: no red arrows are drawn. That is an earlier run's judgement from the data, not looked at again.
- compose writes a map number under each Pso'Xja name (E-04), while psoxja-one-arrow says the names have none.
- Where the sea ends in the north and south is a free choice: no source shows a shore there.
""")
