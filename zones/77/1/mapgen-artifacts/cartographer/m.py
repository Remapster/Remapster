from PIL import Image
o=Image.new("RGB",(1800,2400))
for i in range(8):
    o.paste(Image.open(f"views/p{i+1}.png").convert("RGB"),((i%2)*900,(i//2)*600))
o.save("views/pm.png")
