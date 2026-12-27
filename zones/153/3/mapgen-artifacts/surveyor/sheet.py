from PIL import Image
n=['westfall','eastfall','hall','root','end','bump','passage','rocks']
s=Image.new('RGB',(2048,3072//2*1+768*0+0+0) if 0 else (2048,1536))
for i,k in enumerate(n):
    im=Image.open(f'views/{k}.png').convert('RGB').resize((512,384)); s.paste(im,((i%4)*512,(i//4)*384))
s.crop((0,0,2048,768)).save('views/sheet.png')
