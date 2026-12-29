s=open('scratch/draw.py').read()
s=s.replace("""id="floor-{a}-past-{i+1}\"""","""id="floor-{fid()}\"""").replace("""id="floor-{a}\"""","""id="floor-{fid()}\"""")
s=s.replace("out='';n=0","import itertools\nk=itertools.count(1)\ndef fid(): return next(k)\nout=''")
open('scratch/draw.py','w').write(s)
