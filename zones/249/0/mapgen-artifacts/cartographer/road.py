p='out/drawing.svg';s=open(p).read()
for a,b in (('d="M1000,893 L1048,893 L1048,760','d="M1000,820 L1048,826 L1048,760'),
 ('data-layer="floor-L0" d="M1000,893 L1001,921','data-layer="floor-L0" d="M1000,820 L1000,893 L1001,921'),
 ('L1048,909 L1048,893 Z','L1048,909 L1048,893 L1048,826 Z'),
 ('data-layer="walls" d="M1000,893 L1001,921','data-layer="walls" d="M1000,820 L1000,893 L1001,921'),
 ('d="M1048,893 L1048,909','d="M1048,826 L1048,893 L1048,909')):
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w').write(s)
