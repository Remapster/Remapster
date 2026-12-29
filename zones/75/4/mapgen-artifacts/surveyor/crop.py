from PIL import Image
im=Image.open('views/walls-all-halls.png'); print(im.size)
im.crop((490,510,780,795)).resize((1450,1425),3).save('views/crop.png')
