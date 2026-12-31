from PIL import Image
import glob
fs=[glob.glob(f'views/{d}2/*.png')[0] for d in ('west','east','south','north','gate')]
a=[Image.open(f).convert('RGB') for f in fs]
c=Image.new('RGB',(2620,1700),'white')
c.paste(a[0],(0,0));c.paste(a[1],(1310,0));c.paste(a[2],(0,620));c.paste(a[3],(910,620));c.paste(a[4],(1680,620))
c.save('scratch/m1.png')
v=[Image.open(f'views/v{i}.png').convert('RGB') for i in range(1,6)]
c=Image.new('RGB',(2080,2330))
for i,x in enumerate(v): c.paste(x,((i%2)*1040,(i//2)*780))
c.save('scratch/m2.png')
