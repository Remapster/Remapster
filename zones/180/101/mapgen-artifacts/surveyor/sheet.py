from PIL import Image
n=["arch47","arch48","arch49","g1","g2","g3","g4"]
s=Image.new("RGB",(1920,720))
for i,k in enumerate(n): s.paste(Image.open(f"views/{k}.png").convert("RGB"),(480*(i%4),360*(i//4)))
s.save("views/sheet.png")
