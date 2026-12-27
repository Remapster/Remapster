from PIL import Image
ims=[]
for n in ("2","8","12"):
    im=Image.open(f"scratch/w{n}.png").convert("RGB"); s=(1234-34)/512
    ims.append(im.crop([int(34+s*v) for v in (242,196,308,254)]).resize((620,545),0))
o=Image.new("RGB",(1880,545))
for i,m in enumerate(ims): o.paste(m,(i*630,0))
o.save("scratch/crop.png")
