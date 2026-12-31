from PIL import Image
im=Image.open('views/map-1020-1145-1095-1215-x8.png').convert('RGB')
for n,(x,y) in dict(inside=(1056,1186),floor=(1040,1180),floor2=(1070,1190),outside=(1030,1155)).items(): print(n,'%02x%02x%02x'%im.getpixel(((x-1020)*8,(y-1145)*8)))
