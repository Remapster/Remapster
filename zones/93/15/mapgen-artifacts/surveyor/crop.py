from PIL import Image
im=Image.open('views/walls-all-mine.png'); print(im.size)
im.crop((495,560,705,795)).resize((1260,1410),3).save('views/walls-crop.png')
