from PIL import Image
im=Image.new('RGB',(2560,960))
for i,n in enumerate('n1 n1b n2 n3 e2 etop top'.split()):
    im.paste(Image.open(f'views/{n}.png').convert('RGB'),((i%4)*640,(i//4)*480))
im.save('views/sheet3d.png')
