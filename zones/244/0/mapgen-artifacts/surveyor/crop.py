from PIL import Image
a=[]
for n in ("street","stables"):
    i=Image.open(f"views/walls-all-{n}.png").convert("RGB"); s=(i.width-60)/512 if 0 else 1200/512
    a.append(i.crop((int(34+175*s),int(34+180*s),int(34+300*s),int(34+320*s))).resize((1000,1120)))
o=Image.new("RGB",(2010,1120));o.paste(a[0],(0,0));o.paste(a[1],(1010,0));o.save("scratch/crop.png")
