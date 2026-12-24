from PIL import Image
n=["dunes-tex-40-187-75","dunes-tex-345-277-40","dunes-tex-265-265-60","dunes-tex-132-270-55"]
import glob
f=[g for k in ("40-18","345-27","265-26","132") for g in glob.glob("views/dunes-tex-"+k+"*.png")]
print(f)
s=Image.new("RGB",(1800,1800))
for i,p in enumerate(f[:4]): s.paste(Image.open(p).convert("RGB").resize((900,900)),(i%2*900,i//2*900))
s.save("scratch/sheet.png")
