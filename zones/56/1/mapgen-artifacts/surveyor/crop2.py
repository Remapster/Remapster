from PIL import Image
import glob
for t in("ground","decks"):
    f=f"views/walls-{t}-{t}.png"; i=Image.open(f); s=i.size[0]/512; print(f,i.size)
    i.crop([int(v*s) for v in(180,188,332,322)]).resize((1064,938)).save(f"views/x-{t}.png")
a=Image.new("RGB",(2128,938)); a.paste(Image.open("views/x-ground.png").convert("RGB"),(0,0)); a.paste(Image.open("views/x-decks.png").convert("RGB"),(1064,0)); a.save("views/x-both.png")
