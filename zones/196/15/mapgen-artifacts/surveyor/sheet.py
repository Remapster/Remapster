from PIL import Image
W=Image.new('RGB',(2048,2304))
for i,f in enumerate('abcdef'): W.paste(Image.open(f'views/{f}.png').convert('RGB'),((i%2)*1024,(i//2)*768))
W.save('views/sheet.png')
