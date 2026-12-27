from PIL import Image
im=Image.open('views/walls-cave-cave.png');print(im.size)
s=(1234-34)/512
im.crop([int(34+185*s),int(34+240*s),int(34+275*s),int(34+330*s)]).resize((1000,1000)).save('views/crop06.png')
