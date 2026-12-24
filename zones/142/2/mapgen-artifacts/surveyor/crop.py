from PIL import Image
g=Image.open('gamemap.webp').convert('RGB').crop((156,163,361,368)).resize((1230,1230),3)
g.save('scratch/gm.png')
