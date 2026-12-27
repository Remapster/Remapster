from PIL import Image
n=['1050-793-1082-825','1158-793-1190-825','793-968-825-1000','1222-923-1254-955','1224-1030-1256-1062']
s=Image.new('RGB',(1560,1040))
for i,x in enumerate(n): s.paste(Image.open(f'views/map-{x}-x16.png').convert('RGB'),(i%3*520,i//3*520))
s.save('views/lm.png')
