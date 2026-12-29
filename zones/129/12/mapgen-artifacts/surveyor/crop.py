from PIL import Image
im=Image.open('views/walls-all-cave.png'); print(im.size)
im.crop((540,545,715,745)).resize((1050,1200),Image.LANCZOS).save('scratch/walls-crop25.png')
