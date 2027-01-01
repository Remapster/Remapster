import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='channel-no-water':
        e['text']=("Checked for remark ticket-2026-12-31 and kept: no water is drawn in the sunk channel. I agree with the cartographer's handoff channel-plain. "
        "In the 3D view the dark paving of the channel runs through the doorways of the cross walls I looked at, and the ledge on the doorway's side stops short or is too narrow to be the way, so the channel is the way itself and no hollow beside it. The game map draws plain floor. "
        "Against it: the brief lists 5607.5 square yalms of water here, and W-12 lets the floor data decide at the bottom of a hollow. Whether W-12 covers water that people walk in is for the reviewer or an editor; nobody has looked in the game. "
        "If it is to be water: the cartographer first cuts the channel out of floor-1, then I fill it. The colour needs a word too, rm-f-pond as the ticket says of 167/16, or rm-f-water. This folder has no water.webp, so I would trace the channel from the texture map.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
