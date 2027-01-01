p='out/drawing.svg'; s=open(p,newline='').read()
for i,g,d in ((1,'ruin-west','M676,777 L677,787 L681,791'),(2,'ruin-central','M1188,937 L1189,947 L1193,951'),(3,'ruin-south','M868,1161 L869,1171 L873,1175'),(4,'ruin-scorchvale','M420,1321 L421,1331 L425,1335')):
  a=s.index('<g id="%s"'%g); e=s.index('</g>',a)
  assert 'id="ledge-%d"'%i not in s
  s=s[:e]+'<path id="ledge-%d" data-layer="walls" class="rm-s-wall_built" d="%s"/>\n'%(i,d)+s[e:]
open(p,'w',newline='').write(s)
