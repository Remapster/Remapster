import json
p='scratch/draw.py'; s=open(p).read()
for a,b in [('967,1024 A57,57 0 0 1 984,983")','967,1024 A57,57 0 0 1 983,984")'),('"M1133,980 L1133,1005 A33','"M1108,980 L1133,980 L1133,1005 A33')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
t=open('out/handoff.json').read(); assert 'the short fading floor' in t
open('out/handoff.json','w').write(t.replace('the short fading floor west of it is','the short piece of floor west of it, with a line on its south side, is'))
json.dump([
{"id":"F002","reply":"fixed","text":"The parapet now ends at y 980 and the gallery is open to the stairs from y 966 to 980. A piece of the stairs' floor lies west of it in context, x 1108 to 1133, with the stair's own parapet as its south edge (the same line, turned west at (1133, 980)). Its west end is open. Checked in 3D: the south and west pits have no such stair, their parapets run through.","changed":["wall-te849f","floor-16"]},
{"id":"F001","reply":"fixed","text":"The lines that met are now two paths with mitred corners: wall-te3520 runs from the corridor's east wall round the hall, wall-t3cbc9 from its west wall along the landing, the bridge's west side, round the ring and up the bridge's east side. They take in wall-1, wall-t4bb20, wall-t91b61 and wall-tb4885, which are gone as separate lines. The hall wall stops 1 px short at (983, 984), so that its end does not show through the landing's edge. Shapes and places are otherwise kept.","changed":["wall-te3520","wall-t3cbc9","wall-1","wall-t4bb20","wall-t91b61","wall-tb4885"]}],open('out/replies.json','w'),indent=1)
n=open('out/notes.md').read()
if 'round 2' not in n:
    n+='''
# Round 2

- F002: the head of the stairs from 9/6 is open on the east gallery, with a piece of their floor in `context`. Round 1 took this way for a seam; that was wrong, and the handoff is corrected.
- F001: the round hall's lines are two paths with clean corners. Four line ids went into them.
- Looked at the south and west pits in 3D for a stair like the east one: there is none.
'''
    open('out/notes.md','w').write(n)
