import json,re
IDS="wall-t8c107 wall-t3518d wall-t90e3c wall-t2f6a2 wall-1 wall-2 wall-3 wall-4 wall-5 wall-ta947e wall-tb1ba9 wall-te6c56 wall-t92a88".split()
s=open('out/drawing.svg').read()
for i in IDS:
    s,n=re.subn(r'(<path id="%s" data-layer="walls") data-pit="1"'%i,r'\1',s); assert n==1,i
assert 'data-pit' not in s
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json')); by={e['id']:e for e in h}
e=by['dry-pits']; e['id']='basins-are-ponds'
e['text']=("All 13 basins hold deep water and are ponds, not pits (hollows-with-water, W-12). This takes back the older entry dry-pits, which called them dry: the 3D view does not show this water. "
"Decorator: fill each with the pond colour, rm-f-pond (S-03), right up to its line. The closed outlines on walls are "+", ".join(IDS)+". They have no mark and no floor inside, so until the fill is there they show bare paper. The strip between wall-te6c56 and wall-t92a88 is a walkway and stays floor. The game map shows plain floor at all of them.")
by['crossing-pits-widened'].update(id='crossing-ponds-widened',text="In the crossing room the three ponds are drawn up to the room's walls, over a ledge 2 yalm wide that would vanish between two lines. The walkways between them are drawn 8 px wide where the data has about 6, so that they stay open.")
by['hall-pits'].update(id='hall-ponds',text="The small blocks in the two wide halls are ponds against the walls with a footbridge 6 px wide between each pair. The game map leaves them out. The smaller one of each pair is only 6 by 4 px, so nearly all of it is line and little of the pond colour will show.")
g=by['gutters-left-out']; g['for']=["reviewer","decorator","editor"]
g['text']=("Not drawn on purpose: the gutter down the middle of the sewer corridors and the sunken floors of the north and south square rooms (about 1 yalm deep), and the gutters 3 px wide and 2 yalm deep in the square rooms at (1056, 1056) and (1184, 1056). The game map has none of them, and two wall lines would close up over them. "
"The brief's table of hollows with water lists those two square-room gutters and their ends as shallow water; hollows-with-water names only the 13 deep basins. Question for the editor: should these gutters show as water, although they have no room for an edge on both sides?")
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
