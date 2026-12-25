from PIL import Image
im=Image.open('views/map-580-840-980-1140-x2.png').convert('RGB')
print([ '#%02x%02x%02x'%im.getpixel(((x-580)*2,(y-840)*2)) for x,y in [(700,1030),(652,926),(622,928),(608,910),(608,882),(622,866),(637,866),(866,1104),(890,1118),(957,1118)]])
