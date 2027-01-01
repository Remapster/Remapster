p='out/drawing.svg'; s=open(p,newline='').read()
for a,b in [('d="M1466,1134 L1459,1133 L','d="M1466,1133 L1459,1132 L'),
 ('L1450,1144 L1460,1139 L1466,1139"','L1450,1144 L1460,1140 L1466,1140"'),
 ('L1460,1139 L1470,1139 L1470,1134 L1459,1133 L','L1460,1140 L1470,1140 L1470,1133 L1466,1133 L1459,1132 L')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w',newline='').write(s)
