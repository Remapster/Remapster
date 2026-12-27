from PIL import Image
import glob
im=Image.open('views/map-448-1088-704-1344-x5.png').convert('RGB')
for x,y in[(580,1248),(600,1248),(630,1248),(544,1190.5),(590,1184),(544,1184),(546,1247)]:
    print(x,y,'#%02x%02x%02x'%im.getpixel((int((x-448)*5),int((y-1088)*5))))
