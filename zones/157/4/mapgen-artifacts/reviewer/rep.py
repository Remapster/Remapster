p='out/report.md'
s=open(p).read()
old=s[s.index('# Review'):s.index('What I am unsure of:')]
new='''# Review r0 of 157/4, Middle Delkfutt's Tower, after the zone review

F001 and F002 are fixed, and there are no new findings. All 26 cells were looked at. Against the last review, map.svg differs only in the label Fourth Floor with its glow and in the style of the tower outline.

My first review missed F001: I took the empty labels.json as right because the decorator's handoff said the floor's name belongs to the title banner. The banner does not have it.

Reach, doors, labels, leaders and drops are clean. The 7 loose ends lint names are the sides of the platforms' steps and the foot of the ring wall, all meant.

'''
s=s.replace(old,new).rstrip()+'''
- **Match with the other floors.** F002 asks for the outline as on 157/5, 157/6, 157/7 and 157/9, and F001 for the label as on 157/5 and 157/7. Those maps are not in my folder, so I checked only that this map has what the findings ask for.
'''
open(p,'w').write(s)
