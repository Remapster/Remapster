import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave is true to the data and close to the game map, every way is open, and the three one-way arrows now fit their narrow ways. Marjami Ravine stands at the north crystal. The name the ticket asks for at the south crystal is left out, rightly: people only arrive there, and N-02 gives such places no name."
d['remarks']={"decorator:ticket-2026-12-31":"Not followed, and rightly so. The brief marks the teleport at (1022, 1182) 'people only arrive here', from Ra'Kaznar Inner Court, and N-02 (Akaden and Spalose, 2026-12-30) says that places of arrival have no name. The editors' rule ranks above this remark by Bev. The same rule asks for Marjami Ravine at the north crystal, where people leave, and the map has it. The mark is set by hand: if people can also leave at the south crystal, the name belongs there."}
d['changes']=[{"id":"F002","status":"fixed","why":"drop-north, drop-west and drop-east are now 55 to 65 % of the full size, as L-06 allows since 2026-12-28. Each head has floor on both sides and lies on no wall; the ledge lines fade only where the arrow crosses them, as E-09 has it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 273/2, Woh Gates

No new findings. All 21 cells were looked at. F002, the arrow too large for narrow ways, is fixed: the three arrows are smaller and lie clear of the walls.

## For the editors to know

- **The ticket's name is not on the map, and I agree with that.** ticket-2026-12-31 asks for "Ra'Kaznar Inner Court" at the south crystal (H-9). The data marks that spot as one where people only arrive, and N-02 says that places of arrival have no name. The ticket does not mention that part of the rule.
- **Marjami Ravine is new at the north crystal (H-6, I-6).** The ticket says nothing else needs to change, but people leave there for zone 266, so N-02 asks for the name.

## What I am unsure of

- **Do people really only arrive at the south crystal?** The mark is set by hand, and nothing else in the data confirms it. If people can also leave there for Ra'Kaznar Inner Court, the name has to go in. A try in the game would settle it.

Two doubts of the last report are smaller now. The simulated walker in `stops.geojson` finds a drop at each of the three ledges, and unseen walls along the sides of both rock bridges. So the arrows at the ledges fit, and the bridges need none. Nobody has tried either in the game for this map, as far as the files say.

## Routes

- North crystal to the north-east cave: H-6, H-7, I-7, I-6, J-6. Clear.
- North-east cave over the lower way to the east end: J-7, I-7, I-8, J-8. The way runs under the east bridge, and the dashes show it. The east end is closed in rock, as on the game map.
- North crystal to the north-west cave and over the west bridge: H-7, G-6, G-7, G-8, G-9. Ends at drop-west; the arrow shows the way down.
- North crystal south to the middle crossing: H-7, H-8. drop-north shows the way down.
- Middle crossing over the east bridge: H-8, I-8, J-8. Clear.
- East chamber south: I-8, H-8, H-9. Ends at drop-east; the arrow shows the way down.
- Middle crossing to the west chamber, under the west bridge: H-8, G-8, F-8, F-9, G-9. Clear.
- South crystal to the south-east cave: H-9, H-10, I-10, I-9. Clear. The crystal has no name, see above.
- South crystal to the south-west cave: H-10, G-9, F-9, F-10, G-10. Clear.
""")
