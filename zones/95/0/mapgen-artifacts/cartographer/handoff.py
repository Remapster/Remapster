import json
p='out/handoff.json'; h=json.load(open(p))
new={
'towers-closed':"East Horutoto Tower, at (1216, 1024). As the remark horutoto-towers-as-115 asks, all three towers are only the tower drawing (rm-tower-horutoto), which is the decorator's. The floorplan has no ring, room, door or stairs there, and the floor runs on under the drawing, with no hole. That the game has no floor inside the towers is known and no mistake. They are solid here: no exit name or arrow.",
'tower-northwest':"Northwest Horutoto Tower, at (816, 528): only the tower drawing on plain floor, see towers-closed.",
'tower-southwest':"Southwest Horutoto Tower, at (752, 1360): only the tower drawing on plain floor, see towers-closed.",
}
for e in h:
    if e['id'] in new: e['text']=new[e['id']]
    if e['id']=='west-cave':
        e['for']=['decorator','reviewer','editor']
        e['meant']=True
        e['applies_to']={'box':[822,1194,864,1212]}
        e['text']=("The tunnel at G-9 is closed toward the plain by ledge-101, from wall to wall at x 860, as the remark balga-tunnel-ledge asks: high side west, 4 to 4.5 yalms. "
          "So svgq reach calls the tunnel an island, which is meant. From inside people can drop out to the plain (east), but not get in. "
          "The exit at its west end is gone on this map, so the dashed line across that end is meant too, and no exit name or brown arrow belongs there. "
          "For the decorator: E-09 has a red one-way arrow for such a drop, pointing east at about (860, 1201); your own feedback on it goes first. "
          "For the editor: with the exit gone and the bank in front, the data shows no way into the tunnel on this map. E-11 would leave it out; it stays because the remark says so.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
