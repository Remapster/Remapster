s=open('scratch/build.py').read()
s=s.replace("895:1151,909:1165","895:1165,909:1151").replace("PIER=[16]","PIER=[18]")
open('scratch/build.py','w').write(s)
