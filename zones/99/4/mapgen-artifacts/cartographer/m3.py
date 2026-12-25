from PIL import Image
s=Image.new("RGB",(1536,768))
for i,n in enumerate(("i50","i54","i58","i62","s56","s60")): s.paste(Image.open(f"views/{n}.png").resize((512,384)),(i%3*512,i//3*384))
s.save("views/m3.png")
