from PIL import Image
import glob
n=['1050-890-1140-970','940-950-1030-1030','895-1280-959-1350','655-1475-710-1530','1420-1540-1475-1595']
I=[Image.open(f'views/map-{b}-x6.png').convert('RGB') for b in n]
W=Image.new('RGB',(1100,1480));W.paste(I[0],(0,0));W.paste(I[1],(550,0));W.paste(I[2],(0,490));W.paste(I[3],(400,490));W.paste(I[4],(740,490))
o=Image.open('views/map-640-860-1300-1200-x2.png').convert('RGB');o=o.resize((1100,566));W.paste(o,(0,913));W.save('scratch/m.png')
