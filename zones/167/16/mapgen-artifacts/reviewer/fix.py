p='out/report.md'
s=open(p).read()
s=s.replace("One pair, in the oval chamber (J-7), was looked at in 3D: they are","Both pairs in the oval chamber (J-7, K-7) were looked at in 3D: they are")
s=s.replace("The oval chamber was looked at in 3D and shows stone; for the others","The oval chamber's east basin was looked at in 3D: a stone floor, with a level dark band low on its wall that could be a water mark or very clear water. The game map shows no water there, so none is asked for (S-01). For the others")
open(p,'w').write(s)
