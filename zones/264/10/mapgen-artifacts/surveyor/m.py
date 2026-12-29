from PIL import Image
import sys
fs=sys.argv[2:]
ims=[Image.open('views/%s.png'%f).convert('RGB') for f in fs]
W=ims[0].width;H=ims[0].height
o=Image.new('RGB',(W*2,H*((len(ims)+1)//2)))
for i,m in enumerate(ims):o.paste(m,(i%2*W,i//2*H))
o.save(sys.argv[1])
