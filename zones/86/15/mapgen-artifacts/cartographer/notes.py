import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='pits']
h.insert(0,{"id":"ponds","for":["decorator","reviewer"],"text":"The three side caves are ponds (F001), not pits. The drawing has no floor in them until the water is there. Lay the water over each whole cave, from the rock wall (wall-1, wall-2, wall-3) to the edge of floor-1 in its mouth. That edge is the shore: wall-1 (1220,870) (1220,872) (1222,885) (1232,893) (1242,889); wall-2 (1050,1093) (1036,1093) (1027,1103) (1030,1112); wall-3 (950,932) (952,941) (948,947) (941,951) (934,948). It has no wall line on purpose: its thin edge comes with the water. The rock pillars in the two large ponds are not drawn.","applies_to":{"box":[926,832,1282,1152]}})
for e in h:
    if e['id']=='damp-hollows': e['text']="The hollows of darker sand away from the three side caves are plain floor, about 1 yalm deep. The data flags them as water, but the game map shows plain floor there. Only the hollows in the mouths of the three side caves belong to the ponds."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"data-pit is off all three. Each keeps its outer line as the rock wall and is open across its mouth. floor-1 now ends at the shores you gave, with the end points set on the wall lines (up to 2 px off). No wall runs along the shores; the handoff gives the decorator their points. The other hollows stay plain floor.","changed":["wall-1","wall-2","wall-3","floor-1"]}],open('out/replies.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace("# Report: 86/15 Everbloom Hollow, round r0\n\nNo remarks and no findings were open.\n","# Report: 86/15 Everbloom Hollow, round r1\n\n**F001, fixed.** The three side caves are ponds, not pits. The pit marks and the lines across the mouths are gone, the outer rock walls stay, and the floor ends at the shores. Nothing else in the drawing changed. Until the decorator adds the water, the three show bare paper.\n")
L=s.split('\n')
L=[l for l in L if not l.startswith('- The three side caves are drawn as pits') and not l.startswith('- The exact line of each drop')]
s='\n'.join(L).replace("- The hollows of darker sand are plain floor","- The hollows of darker sand away from the ponds are plain floor").replace("beside the large pits","beside the two large ponds")
s=s.replace("**Unsure**\n","**Unsure**\n- The ponds' water surface does not show in the 3D views, so its height is not measured.\n")
open('out/report.md','w').write(s)
