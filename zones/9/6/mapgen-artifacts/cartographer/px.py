from PIL import Image
im=Image.open('views/map-1085-955-1215-1090-x7.png').convert('RGB')
for x,y in [(1128,972),(1112,972),(1101,972),(1101,995),(1103,1024),(1120,1024),(1138,972),(1138,990),(1120,1060)]: print((x,y),'#%02x%02x%02x'%im.getpixel(((x-1085)*7+3,(y-955)*7+3)))
