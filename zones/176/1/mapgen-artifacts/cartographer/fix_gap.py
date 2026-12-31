p='out/drawing.svg'; s=open(p).read()
new=['1030,1028','1022,1036','1012,1039','1007,1041']
w_old=' L1008,1039 L1028,1029 '; assert s.count(w_old)==2, s.count(w_old)
s=s.replace(w_old,' '+' '.join('L'+q for q in reversed(new))+' ')
o='L998,1049 L1005,1043'; assert s.count(o)==1
s=s.replace(o,'L998,1049 L1006,1043')
open(p,'w').write(s)
