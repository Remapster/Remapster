from PIL import Image
import sys
fs=sys.argv[2:]
W=Image.new('RGB',(3*700,-(-len(fs)//3)*525))
for i,f in enumerate(fs): W.paste(Image.open(f).convert('RGB').resize((700,525)),(i%3*700,i//3*525))
W.save(sys.argv[1])
