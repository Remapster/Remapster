from PIL import Image
import glob
n=['1120-715-1165-765-x10','1080-1160-1125-1230-x8','1120-925-1175-975-x9','1245-935-1330-1010-x7','895-800-935-850-x8','1195-1090-1245-1145-x8']
ims=[Image.open(f'views/texture.forest-{k}-ruler.png').convert('RGB') for k in n]
W=700
m=Image.new('RGB',(W*3,1300))
for i,im in enumerate(ims):
    im.thumbnail((W,650)); m.paste(im,(i%3*W,i//3*650))
m.save('views/m3.png')
