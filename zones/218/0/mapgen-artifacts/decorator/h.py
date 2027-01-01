import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='maw-no-name']
for e in h:
    if e['id']=='no-exits':
        e['text']="The map has no zone lines (rows 13 to 28 of the brief's table), so it has no exit names or arrows. Three names are all the game map prints, but for its title; the fourth, South Gustaberg, is the maw's (N-02)."
    if e['id']=='small-ruin-stones':
        e['text']+=" The cartographer's ledge-1 to ledge-4 now mark the edge of the four larger slabs; the paving itself stays undrawn."
h.append({"id":"maw-name-place","for":["reviewer"],"applies_to":{"box":[1268,616,1497,688]},
 "text":"The name South Gustaberg belongs to the maw at (1481, 672), by N-02. It stands where mg placed it, on the high ground north-west of the maw, clear of every line, 47 px from the maw and without a leader. I left it there, as a placed teleport name moves only off something it lies on."})
h.append({"id":"slab-ledges-no-arrow","for":["reviewer"],"applies_to":{"feature":"ledge-1"},
 "text":"The four ledges of the remark slab-ledges, ledge-1 to ledge-4, have no red arrow, stairs or name: people walk round both ends, and the remark asks that no arrow comes back."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
