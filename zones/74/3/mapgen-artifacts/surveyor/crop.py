from PIL import Image
im=Image.open('views/n1.png'); w,h=im.size
o=Image.new('RGB',(w*3//2,h//2))
for i,n in enumerate(('n4','n5','n6')): o.paste(Image.open(f'views/{n}.png').convert('RGB').resize((w//2,h//2)),(i*w//2,0))
o.save('views/necks.png')
