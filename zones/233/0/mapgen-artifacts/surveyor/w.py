import sys
from PIL import Image
m=Image.open('views/walls-all-chateau.png') if len(sys.argv)<3 else Image.open(sys.argv[2])
s=m.size[0]/512
m.crop([int(v*s) for v in (176,206,316,306)]).resize((1540,1100)).save('scratch/w-%s.png'%sys.argv[1])
