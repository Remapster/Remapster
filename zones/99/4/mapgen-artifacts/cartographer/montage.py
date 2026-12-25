from PIL import Image
ims=[Image.open(f"views/p{m}.png").resize((512,384)) for m in (1,2,4,5,6)]+[Image.open(f"views/{n}.png").resize((512,384)) for n in ("o1","o2","o5","o6")]
s=Image.new("RGB",(1536,1152))
for i,m in enumerate(ims): s.paste(m,(i%3*512,i//3*384))
s.save("views/mont.png")
