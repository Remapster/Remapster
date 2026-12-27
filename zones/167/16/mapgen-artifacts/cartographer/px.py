from PIL import Image
im=Image.open('preview/map.png').convert('RGB'); k=2
for n,pp in {'up':[(610,1186),(580,1186),(546,1186),(546,1200),(546,1222),(546,1235),(560,1250),(600,1250),(635,1250)],'main':[(700,1122),(1470,890)],'down':[(830,1122),(850,1122),(864,1122),(864,1135),(864,1150)]}.items(): print(n,[im.getpixel((x*k,y*k)) for x,y in pp])
