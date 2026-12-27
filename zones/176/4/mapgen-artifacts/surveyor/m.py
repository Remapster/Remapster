from PIL import Image
n=["j1","pool","nookE","sw","hall","rock","p94","p86","pass"]
m=Image.new("RGB",(2048,1536))
for i,k in enumerate(n):
    m.paste(Image.open(f"views/{k}.png").convert("RGB").resize((682,512)),((i%3)*682,i//3*512))
m.save("views/m.png")
