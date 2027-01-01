import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); ax=sys.argv[2]; fix=int(sys.argv[3]); 
for i in range(int(sys.argv[4]),int(sys.argv[5]),7): print(i, im.getpixel((fix,i) if ax=='y' else (i,fix)))
