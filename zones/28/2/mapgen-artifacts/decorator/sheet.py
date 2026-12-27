import sys
from PIL import Image
fs=sys.argv[2:];ims=[Image.open(f).convert('RGB') for f in fs]
W=Image.new('RGB',(3*640,480*((len(ims)+2)//3)))
for i,m in enumerate(ims): W.paste(m.resize((640,480)),((i%3)*640,(i//3)*480))
W.save(sys.argv[1])
