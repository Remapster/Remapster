from PIL import Image
P="881,1156 968,959 1029,1016 1040,826 1090,956".split()
o=Image.new("RGB",(5*400,800))
for i,p in enumerate(P):
    for j,k in enumerate("ts"): o.paste(Image.open(f"views/{k}-{p}.png").convert("RGB").resize((396,396)),(i*400,j*400))
o.save("views/trees.png")
a=Image.open("views/hut-top2.png").convert("RGB").resize((768,768));b=Image.open("views/hut-ob.png").convert("RGB")
c=Image.new("RGB",(1792,768));c.paste(a,(0,0));c.paste(b,(768,0));c.save("views/hut2.png")
