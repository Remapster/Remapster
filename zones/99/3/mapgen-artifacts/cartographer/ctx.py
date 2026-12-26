p='out/drawing.svg'; s=open(p).read()
for a,b in (("M832,1114 L812,1114 L812,1126 L832,1126 Z","M832,1114 L792,1114 L792,1126 L832,1126 Z"),
            ("M1024,1370 L1004,1370 L1004,1382 L1024,1382 Z","M1024,1370 L984,1370 L984,1382 L1024,1382 Z")):
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
