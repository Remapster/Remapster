for p,a,b in (('out/drawing.svg','d="M1514,1396 L1527,1390 L','d="M1518,1398 L1528,1392 L'),
 ('out/handoff.json','1514,1396','1518,1398'),
 ('out/replies.json','The last point of each is gone: wall-17 ends at 1514,1396 and wall-22 at 1478,1399.','The hooks are gone. wall-22 ends at 1478,1399. wall-17 tapers out at 1518,1398, not at 1514,1396: there it lay within 6 px of wall-22, and compose gave it a blunt end.')):
    s=open(p).read(); assert s.count(a)==1,(p,s.count(a)); open(p,'w').write(s.replace(a,b))
