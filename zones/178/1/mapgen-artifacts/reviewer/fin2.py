import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="All three findings of the zone review are fixed. The side ways of the five entrance halls are shut by the hall's wall with a pale stub behind, and the two basins have their neck and are filled as ponds. All exits and passages are still open, and nothing beside the changes broke. No new findings."
d['changes']=[
 {"id":"F001","status":"fixed","why":"wall-17 and wall-38 have no data-pit any more; each closed outline has a round end in the hall, a neck and a wider far end, as the game map draws it, and the hall's wall meets it on both sides."},
 {"id":"F002","status":"fixed","why":"basin-west and basin-east are rm-f-pond on the same points as wall-17 and wall-38; the colour reaches the line all round, with no strip of floor between."},
 {"id":"F003","status":"fixed","why":"In all five halls the wall runs straight past the doorway and wall-61 to wall-65 behind it are pale and meet it. The 3D view from inside each hall shows a carved slab that fills the doorway. The ways on into the zone stay open."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),d['new'])
