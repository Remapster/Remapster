from PIL import Image
S=Image.new('RGB',(1440,1700)); n=['685-945-745-1005','852-1130-912-1190','977-1322-1037-1382']
for i,k in enumerate(n): S.paste(Image.open(f'views/c/map-{k}-x8.png').convert('RGB'),(i*480,0))
S.paste(Image.open('views/c/map-690-550-840-800-x5.png').convert('RGB'),(0,480))
S.save('views/sheet3.png')
