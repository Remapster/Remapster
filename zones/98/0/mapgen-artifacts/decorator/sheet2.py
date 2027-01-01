from PIL import Image
n=['1068-860-1108-900','997-1043-1037-1083','1420-1350-1460-1390','680-730-720-770','705-825-745-865','749-737-789-777']
s=Image.new('RGB',(1470,980))
for i,k in enumerate(n): s.paste(Image.open(f'views/map-{k}-x12.png').convert('RGB'),((i%3)*490,(i//3)*490))
s.save('views/after.png')
