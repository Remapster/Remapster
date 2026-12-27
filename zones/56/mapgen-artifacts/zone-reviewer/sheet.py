from PIL import Image
ims=[Image.open(f'maps/{m}/views/map-64-64-1984-1984-x1.png').convert('RGB').crop((560,520,1500,1500)) for m in range(2,11)]
o=Image.new('RGB',(940*3,980*3))
for i,k in enumerate(ims): o.paste(k,(i%3*940,i//3*980))
o.save('scratch/all.png')
