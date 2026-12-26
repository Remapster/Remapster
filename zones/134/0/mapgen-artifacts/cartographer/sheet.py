from PIL import Image
o=Image.new('RGB',(1440,720))
for i in range(5): o.paste(Image.open('views/g%d.png'%(i+1)).convert('RGB'),(480*(i%3),360*(i//3)))
o.save('views/g.png')
