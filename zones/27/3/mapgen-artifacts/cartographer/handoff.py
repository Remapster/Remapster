import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='channel-west':
        e['text']=("Water, by the remark hollows-with-water: the channel (ledge-tf20e4) and its two short outlets at the east and south wall (ledge-1, ledge-2) are ponds, no pits. "
          "Decorator: fill each of the three with the pond colour, rm-f-pond (S-03), up to its line; points inside are (900, 896), (924, 880) and (900, 925). "
          "This takes back what older handoffs say about a dry channel or pit here that gets no water: the floor data has deep water at the bottom, 2 yalms down, which the 3D view does not show. "
          "The closed lines are the edges and stay; they have no mark and no floor inside, so they look like bare paper until they are filled. The floor between the channel and its outlets is plain floor. The two square hatches beside them (hatches-west) are holes, not water.")
    if e['id']=='channel-east':
        e['text']=("Water, as in channel-west: ledge-ta1a7f, ledge-3 and ledge-4 are ponds, no pits. Decorator: fill each with rm-f-pond (S-03); points inside are (1148, 1152), (1124, 1136) and (1148, 1181). "
          "This takes back the older handoff about a dry pit here. The two square hatches (hatches-east) are holes, not water.")
    if e['id']=='east-corridor-ends':
        e['for']=['decorator','reviewer','editor']
        e['text']=("The corridors behind doors _0rc and _0rd end open where the data ends, at (1472, 768) and (1344, 1280), with no exit or passage listed. The 3D view of the zone shows nothing beyond but a fall of about 25 yalms. The loose wall ends there are meant. "
          "Question for the editor: E-01 says open where the floor ends at the data's edge, and also a wall line where the ground ends with no exit or passage. Left open as in the last reviewed map; should a wall close each end? Not known whether people can get in through the two doors.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
