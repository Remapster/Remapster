P='out/drawing.svg'; s=open(P).read()
o='d="M852,788 L854,781 L872,781"'; assert s.count(o)==1
s=s.replace(o,'d="M852,788 L854,780 L866,780 L872,781"'); open(P,'w').write(s)
