from PIL import Image
for t in("ground","decks"):
    i=Image.open(f"views/walls-all-{t}.png"); print(i.size); s=i.size[0]/512
    i.crop([int(v*s) for v in(180,188,332,322)]).resize((1520,1340)).save(f"views/w-{t}.png")
