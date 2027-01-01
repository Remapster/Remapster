from PIL import Image
o=Image.new('RGB',(1600,1500))
for i,n in enumerate([1,2,4,3,5,6,7,8,9,10]):
    o.paste(Image.open(f'views/g{n}.png').convert('RGB').resize((520,390)),((i%3)*530,(i//3)*375))
o.save('views/sheet.png')
