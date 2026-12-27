from PIL import Image
o=Image.new('RGB',(2460,1230))
for i,c in enumerate('gijk'): o.paste(Image.open(f'views/{c}.png').convert('RGB').resize((820,615)),(i%3*820,i//3*615))
o.save('scratch/m2.png')
w=Image.open('views/walls-all-oubliette.png');s=w.size[0]/512
w.crop([int(v*s) for v in(125,185,385,355)]).resize((2080,1360)).save('scratch/w2.png')
