from PIL import Image;import sys
v=[Image.open(p).convert('RGB') for p in sys.argv[2:]]
w,h=v[0].size;m=Image.new('RGB',(w*2,h*((len(v)+1)//2)))
for i,a in enumerate(v): m.paste(a.resize((w,h)),(w*(i%2),h*(i//2)))
m.save(sys.argv[1])
