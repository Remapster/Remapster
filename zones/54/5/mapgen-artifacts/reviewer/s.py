import sys,glob
from PIL import Image
f=sys.argv[1]; im=Image.open(f).convert('RGB')
for n,x,y in [('G9 deck',855,1103),('G9 deck back',868,1098),('G9 ramp',868,1107),('H9n deck',1001,1103),('H9n back',988,1098),('H9n ramp',988,1106),('H9s deck',1001,1137),('H9s ramp',988,1133),('H8n deck',1001,1038),('H8n ramp',988,1042),('H8s deck',1001,1072),('H8s ramp',988,1068),('ground',928,1056)]:
    print(n, '#%02x%02x%02x'%im.getpixel((int((x-836)*8),int((y-1024)*8))))
