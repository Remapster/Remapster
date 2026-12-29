from PIL import Image
im=Image.open('views/walls-all-waterways.png'); print(im.size)
im.crop((380,440,840,830)).resize((1840,1560),Image.LANCZOS).save('views/crop.png')
