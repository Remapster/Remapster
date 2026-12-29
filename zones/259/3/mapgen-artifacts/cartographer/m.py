from PIL import Image
im=[Image.open(f'views/s-{k}.png').convert('RGB').resize((500,500)) for k in ['w','n','e','s','up','top','back','down']]
o=Image.new('RGB',(2000,1000))
for i,x in enumerate(im): o.paste(x,(i%4*500,i//4*500))
o.save('views/m.png')
