import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='fumarole-pits':
        e['id']='fumarole-ponds'
        e['text']=("The 14 closed outlines wall-21, 24, 25, 27, 30, 32, 35, 36, 39, 40, 42, 45, 46 and 49 are ponds (hollows-with-water, W-12): the floor data has deep water at the bottom of each. "
        "The decorator fills each one, right up to its line, with the pond colour, rm-f-pond (S-03). The line in walls is the edge already, and the floor has a hole there. "
        "Points inside them, in px: (687, 977), (627, 1007), (653, 1035), (594, 1040), (619, 1044), (641, 1057), (625, 1063), (655, 1082), (639, 1087), (721, 1011), (661, 1101), (685, 1105), (628, 1108), (623, 1136). "
        "Until they are filled they show as bare paper. The other small outlines there, some sharing a side with a pond, are rocks and stay plain. "
        "This takes back the older notes called fumarole-pits, the cartographer's and the surveyor's: these are no dry pits. The 3D view and the texture do not show this water.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
new='''## This run, round r0

- **hollows-with-water**, done: the 14 hollows of The Fumaroles are ponds now. I took `data-pit` off wall-21, 24, 25, 27, 30, 32, 35, 36, 39, 40, 42, 45, 46 and 49. Their lines are the same, in place and size, with no floor inside. The rocks beside them are unchanged.
- The handoff asks the decorator to fill each with `rm-f-pond`, and takes back the older notes about dry pits. Until then they show as bare paper.
- Nothing else in the drawing changed.

## Last run, round r1
'''
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep('## Round r1\n',new)
rep('The rest of this report is from round r0, which had no remarks and no findings, and still holds.','The rest of this report is from round r0 of the last run. It still holds, and what it says of The Fumaroles is brought up to date.')
rep('- The Fumaroles: pits are marked `data-pit`, and the rocks beside them are plain outlines.','- The Fumaroles: 14 ponds as closed lines without floor, for the decorator to fill, and the rocks beside them as plain outlines.')
rep('- Whether the pits hold water. The data flags some; the 3D pictures show dark ground.\n','')
open(p,'w').write(s)
