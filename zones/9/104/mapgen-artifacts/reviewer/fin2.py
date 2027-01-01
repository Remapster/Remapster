p='out/report.md'; s=open(p).read()
s=s.replace("heights and 3D views only.","heights and 3D views only. The 3D views are from the last review of this same drawing; the routes were walked again on the picture in this one.")
open(p,'w').write(s)
