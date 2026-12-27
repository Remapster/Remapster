from PIL import Image
im=[Image.open(f'views/{c}.png').convert('RGB').resize((820,615)) for c in 'abcdef']
o=Image.new('RGB',(2460,1230))
for i,x in enumerate(im): o.paste(x,(i%3*820,i//3*615))
o.save('scratch/m.png')
w=Image.open('views/walls-all-oubliette.png');print(w.size)
s=w.size[0]/512
w.crop([int(v*s) for v in(125,185,385,355)]).resize((2080,1360)).save('scratch/w.png')
