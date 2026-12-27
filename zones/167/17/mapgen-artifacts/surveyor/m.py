from PIL import Image
import sys
fs=[l.strip() for l in open(sys.argv[1])]
m=Image.new('RGB',(1640,620))
for i,f in enumerate(fs): m.paste(Image.open(f).convert('RGB').resize((410,308)),(i%4*410,i//4*310))
m.save(sys.argv[2])
