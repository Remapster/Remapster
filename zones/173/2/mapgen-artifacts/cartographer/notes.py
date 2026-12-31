import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stream-openings':
        e['text']=("The two hollows at the east end of the hall, M-7 (wall-5) and N-8 (wall-t3089e), hold deep water: they are ponds, no pits (remark hollows-with-water, W-12). "
        "Decorator: fill each with the pond colour, rm-f-pond (S-03), right up to its line. This takes back what older handoffs and finding F005 say about dry pits filled by compose: the lines have no data-pit any more, so without your fill they show as bare paper. No red arrow (E-09). "
        "The 3D view shows bare ground there because it does not have this water. Each line is one closed wall line, unmoved, with no floor inside. "
        "The north pond's line is also the cave wall from (1701, 900) to (1730, 900): wall-t626de and wall-13 end on it. The south pond's rim is the hall's south wall from (1716, 1002) to (1740, 1002): wall-t62aa1 and wall-14 end on it, with no floor behind (remark pit-meets-wall). "
        "The walkable data shows floor there; it is a steep bank. The only way past is the land bridge between the two ponds. The tunnel mouths north and south, with the bit of water at (1720, 1020), lie behind the walls and are left out.")
    if e['id']=='hall-rocks':
        e['text']=e['text'].replace('They are no pits and no pools','They are no pits and no ponds')
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
