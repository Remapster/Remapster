import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='pits':
        e['for']=['cartographer','decorator','reviewer']
        e['text']=("Four deep pits, their bottoms about 5 to 8 yalm below the floor, pinch the two tunnels; the way runs between each pair. "
        "All four open into the cave wall, so each is one closed line whose outer side runs along the wall (ticket #350, W-11). "
        "Corners of their openings, in map units, about 0.5 exact: upper tunnel north (318,214) to (323,223), wall side near (321,214); "
        "upper tunnel south (314,226) to (320.5,233), wall side near (317,233); lower tunnel north (319.5,247) to (326,254), wall side near (323,247); "
        "lower tunnel south (317,257) to (322,265.5), wall side near (319,265). "
        "The dark stubs beyond the wall line are the pits going on under the rock: no floor, and not part of the opening. "
        "The wall preview runs round some of these stubs: do not use those lines. The branching shape in the upper south pit is a coral, not floor. "
        "The game's map draws the pits as grey shapes.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("There were no notes and no findings.","""## This run (ticket #350, holes and pits)

The trim is unchanged: the four pits show whole in it, and the ticket asks for other lines and fills, which are the cartographer's and the decorator's. Cover and wall preview were run again: the cover passes with the same figures. The handoff on the pits now says that all four open into the cave wall, and where each opening lies.

There was no feedback and no open finding for the surveyor.""")
s+="- The corners of the pits in the handoff are read off the picture, to about half a map unit.\n"
open(p,'w').write(s)
