from PIL import Image
n=["v3mid","v3nwp","v4np","v4hp","v4way","v4back"]
o=Image.new("RGB",(2400,1200))
for i,k in enumerate(n): o.paste(Image.open(k+".png").convert("RGB").resize((800,600)),(i%3*800,i//3*600))
o.save("all2.png")
