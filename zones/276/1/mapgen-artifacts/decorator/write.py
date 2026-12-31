import json
p='out/handoff.json'
d=[e for e in json.load(open(p)) if e['id']=='no-stairs']
d.append({"id":"exit-label","for":["reviewer"],"applies_to":{"box":[824,816,1280,1032]},"text":"Drawn as the remark west-shaft-label asks: the outline west-square is gone, so the shaft has the cartographer's line only. The name Outer Ra'Kaznar stands on one line south-east of the shaft, its middle at (1120, 1008), with a straight leader from a dot at (1165, 888) on the corridor's floor. The exit has no arrow on purpose. The place round (1120, 888) is free for the later sign of the lift; the leader is 45 px from it. The name keeps the exit type, as the remark asks for no other. The data has no zone line there, so exits.json is empty and the label is added by hand from the brief's list of exits."})
d.append({"id":"four-gates-named","for":["reviewer"],"applies_to":{"box":[319,236,1818,1544]},"text":"To check: Moh Gates (919, 254), Woh Gates (471, 960), Sih Gates (1689, 771) and Dho Gates (1108, 1535) now have their names, small and pale, beside their end chambers. No remark asks for them: N-02 gives a teleport to another zone that zone's name. The brief lists all four as 'Teleport to', 'people only leave here'. Their marker is called zone_from, which could also mean a place of arrival; N-02 gives those no name. If they are places of arrival, take out the labels teleport-moh, teleport-woh, teleport-sih and teleport-dho. The teleporters to map 276/2 have no name, as they stay inside the zone."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, 276/1 Ra'Kaznar Inner Court, round r0

## Remark

- **west-shaft-label: done.** The outline `west-square` is taken away, so the shaft has one line only. Outer Ra'Kaznar has no arrow now. The name stands on one line on the bare paper south-east of the shaft, its middle at (1120, 1008), with a straight leader from a dot at (1165, 888) in the corridor. Name and leader are clear of the brown and of the loose bridge piece, and the leader is 45 px from (1120, 888). No sign for the lift is drawn.

## Also changed

- **Four new names:** Moh Gates, Woh Gates, Sih Gates and Dho Gates, small and pale, beside their end chambers. The last run left this open; N-02 names teleports to other zones. The texts come from the brief's list of exits.
- **Handoff:** the entries on the square and on the four unnamed gates are replaced.

## Checked

- The label, leader and decor checks are clean. All parts of the preview were compared with the game map: it prints no other name or landmark.
- `stops.geojson` lists no drop, so there is no red arrow.
- Stairs were not measured again. The earlier result stands: the slopes are ramps.

## Unsure

- Whether the four gates are ways out or places of arrival. The brief says people leave there, but the marker is called `zone_from`. If people only arrive there, the four names go.
- The place of the exit to Outer Ra'Kaznar is set by hand and not exact.
""")
