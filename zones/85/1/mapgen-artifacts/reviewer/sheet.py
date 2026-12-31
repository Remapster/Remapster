from PIL import Image
import glob
fs=['520-912-560-945-x12','950-650-1000-690-x10','1215-1400-1275-1465-x10','780-1025-825-1085-x10','755-1100-800-1145-x12','525-1070-565-1110-x12']
fs=[f'views/map-{f}.png' for f in fs]
im=Image.new('RGB',(1860,1340),'white')
for i,f in enumerate(fs):
    im.paste(Image.open(f),((i%3)*620,(i//3)*670))
im.save('scratch/s1.png')
