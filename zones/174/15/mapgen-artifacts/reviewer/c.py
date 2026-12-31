from PIL import Image
im=Image.open('style-guide/sheets/walls.png').convert('RGB'); im.crop((350,5,555,195)).resize((1025,950),3).save('views/w05.png')
