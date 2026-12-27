from PIL import Image
im=Image.open('views/walls-all-street.png'); print(im.size)
im.crop((330,420,830,900)).resize((1500,1440)).save('scratch/w.png')
