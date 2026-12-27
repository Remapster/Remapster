import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB')
for n,x0,y0 in [('N',1024,704+0),('W1',960,832),('W2',960,896),('W3',960,960)]:
    print(n,[im.getpixel((int((x0+dx-960)*3),int((y0+dy-704)*3))) for dx,dy in [(12,32),(20,32),(30,32),(40,26),(40,32),(46,32)]])
for n,y0 in [('E1',832),('E2',896),('E3',960)]:
    print(n,[im.getpixel((int((1152-dx-960)*3),int((y0+dy-704)*3))) for dx,dy in [(12,32),(20,32),(30,32),(40,26),(40,32),(46,32)]])
