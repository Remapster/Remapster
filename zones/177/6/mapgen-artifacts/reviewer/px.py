from PIL import Image
im=Image.open('views/blocks/G-8_H-9/map.webp').convert('RGB')
for y in range(420,640,20): print(y,[im.getpixel((x,y)) for x in range(256,384,16)])
