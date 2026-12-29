def r(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    open(p,'w').write(s)
r('out/handoff.json',[("(seen at (240, 264); the other end is the same in the wall lines)","(seen in 3D at both)"),
("it is a hole in the walkable floor, the game map has nothing there.","it is the thick round pillar in the middle of the chamber (seen in 3D at (192, 272)), and the game map does not draw it.")])
r('out/report.md',[("I looked at (240, 264) from both sides, not at (240, 280).","I trust the view and the game map."),
("- The small loop in the centre of the chambers at (192, 272) and (288, 272): I did not find out what makes the hole in the floor.","- The wall lines have a small loop in the centre of the chambers at (192, 272) and (288, 272): a thick round pillar. I saw the west one in 3D; the east one has the same lines. The game map draws neither, so whether to keep them is for the cartographer.")])
