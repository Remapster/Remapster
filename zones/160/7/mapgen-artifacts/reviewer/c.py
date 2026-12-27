from PIL import Image
im=Image.open('style-guide/sheets/exits.png').crop((115,245,250,345)); im.resize((1080,800),3).save('scratch/e09.png')
