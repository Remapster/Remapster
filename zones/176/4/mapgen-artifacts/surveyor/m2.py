from PIL import Image
m=Image.new("RGB",(2046,1024))
for i,k in enumerate("abcdef"):
    m.paste(Image.open(f"views/{k}.png").convert("RGB"),((i%3)*682,i//3*512))
m.save("views/m2.png")
