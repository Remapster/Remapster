from PIL import Image,ImageDraw
n=['w-closed','e-closed','s-closed','w-open','w-closed-in','e-closed-in','s-closed-in']
s=Image.new('RGB',(4*480,2*380))
for i,k in enumerate(n):
    im=Image.open(f'scratch/{k}.png').convert('RGB').resize((480,360)); x,y=(i%4)*480,(i//4)*380
    s.paste(im,(x,y+18)); ImageDraw.Draw(s).text((x+4,y+3),k,fill='white')
s.save('scratch/sheet.png')
