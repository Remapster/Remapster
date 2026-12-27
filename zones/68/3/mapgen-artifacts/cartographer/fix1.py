p='scratch/build.py'; s=open(p).read()
a="(921,944),(923,928),(935,928),(934,944)]"; assert s.count(a)==1
s=s.replace(a,"(922,950),(927,942),(936,939),(954,940),(973,943),(973,955),(954,952),(940,953)]")
open(p,'w').write(s)
import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='north-exit':
        e['id']='bent-exits'; e['for']=['decorator','reviewer']; e.pop('applies_to',None)
        e['text']="Two ways past an exit bend east; the game's data has nothing past either cut, so the bends are chosen. At (928,768) the lower tunnel lies 24 px north of the cut; the bend points where the game map's arrow points. At (928,960) the round chamber lies 30 px north (F001); the way runs east between chamber and tunnel, open end at about (973,949). The game map's arrow for this exit points west."
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The way past the exit at (928,960) now turns east at about y 945 and ends open at x 973, about 60 px long, between the chamber's wall and the tunnel below. It no longer points at the chamber. The game map's own arrow for this exit points west; east follows the finding and the shared name.","changed":["floor-5"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("The ways past the exit at (928,768) and the passage","The ways past the exits at (928,768) and (928,960) and the passage")
r+="\n## Round r1\n\n- F001, fixed: the way past the exit at (928,960) bends east and ends in the open, clear of the round chamber and of the tunnel below. Nothing else in the drawing changed.\n"
open('out/report.md','w').write(r)
