from PIL import Image,ImageDraw
S=Image.new('RGB',(1280,1920))
for i in range(8):
    im=Image.open(f'views/v{i}.png').convert('RGB');ImageDraw.Draw(im).text((8,8),f'v{i}',fill='red');S.paste(im,((i%2)*640,(i//2)*480))
S.save('views/sheet.png')
