p='scratch/draw.py'; s=open(p).read()
s=s.replace("box(995,835,1053,893)","box(995,835,1053,895)").replace("box(1012,893,","box(1012,895,").replace(",893 ",",895 ").replace(",893'",",895'")
open(p,'w').write(s)
