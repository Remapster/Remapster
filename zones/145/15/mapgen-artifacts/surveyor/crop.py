from PIL import Image
im=Image.open("views/walls-all-caves.png").convert("RGB")
s=1200/512
im.crop([int(34+s*175),int(34+s*188),int(34+s*322),int(34+s*276)]).resize((1380,824),Image.LANCZOS).save("views/wcrop.png")
