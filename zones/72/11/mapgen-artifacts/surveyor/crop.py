from PIL import Image
im=Image.open('views/walls-all-hall.png'); print(im.size)
s=1200/512; o=34
im.crop((int(o+225*s),int(o+214*s),int(o+288*s),int(o+312*s))).resize((1034,1610),Image.LANCZOS).save('views/walls-zoom.png')
