from PIL import Image
n=['a1','a2','a3','a4','bone1','bone2','ruin']
m=Image.new('RGB',(2048,768*4//1))
for i,k in enumerate(n): m.paste(Image.open(f'views/{k}.png').convert('RGB').resize((1024,768)),(1024*(i%2),768*(i//2)))
m.resize((1536,2304)).save('views/montage.png')
