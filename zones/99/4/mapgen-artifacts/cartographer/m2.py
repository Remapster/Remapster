from PIL import Image
s=Image.new("RGB",(1536,768))
for i,n in enumerate(("j2","jz","n5","n6","n7")): s.paste(Image.open(f"views/{n}.png").resize((512,384)),(i%3*512,i//3*384))
s.save("views/m2.png")
