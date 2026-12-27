from PIL import Image
ims=[Image.open(f'views/v{i}.png').convert('RGB').resize((768,576)) for i in range(1,7)]
s=Image.new('RGB',(1536,1728))
for i,m in enumerate(ims): s.paste(m,(i%2*768,i//2*576))
s.save('views/vs.png')
