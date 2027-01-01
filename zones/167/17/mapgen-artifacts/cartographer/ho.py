import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='channel-plain':
        e['for']=['decorator','reviewer','editor']
        e['text']=("Kept after the check that remark ticket-2026-12-31 asks for: the sunk channel stays plain floor, with no line at its edge and no hole in the floor. "
        "It is the floor of the tunnel and no hollow beside the way: mg view shows it running on through the doorways of all eight cross walls, and the stairs from map 167/16 end in three steps down into it. "
        "The doorways lie by turns on opposite sides (cross-wall-1 west, cross-wall-2 east, cross-wall-3 west, cross-wall-4 east), and each wall closes the ledge on its other side, so people must cross the channel; the pictures show no bridge. "
        "The edge is 1 yalm, within the climb. The ledges are about 2.5 px wide and the wall line takes half of that, so with the channel cut out hardly any floor would show. "
        "Against it: the floor data has deep water here, by the remark and the brief, and W-12 does not say what holds for water people walk in. Nobody has looked in the game. "
        "For the reviewer, or an editor: if it is to show as water, the cartographer must first take the channel out of floor-1; water drawn under the floor as it is now would be hidden.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
