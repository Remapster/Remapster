p='out/report.md'; s=open(p,encoding='utf-8').read()
for a,b in [("four at the inner corners of the hall at I-7","four at small posts round the red cross in the hall at I-7"),
 ("are in the finished map, and nothing else moved.","are in the finished map, and gone.md lists nothing lost since the last one.")]:
    assert a in s; s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)
