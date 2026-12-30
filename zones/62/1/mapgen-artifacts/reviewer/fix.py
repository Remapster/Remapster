from PIL import Image
p='out/review-delta.json'; s=open(p).read()
for a,b in [("J-7 near (1225, 874)","J-7 near (1230, 914)"),("F-9 near (788, 1196)","F-9 near (781, 1198)"),("K-6 near (1408, 806)","K-6 near (1410, 803)"),("D-11 near (456, 1428)","D-11 near (451, 1429)"),("I-13 near (1092, 1595)","I-13 near (1099, 1618)"),("the tone step near (1225,874)","the tone step near (1230,914)")]:
    assert a in s,a
    s=s.replace(a,b)
open(p,'w').write(s)
W=Image.new("RGB",(820,400))
for i,f in enumerate(["1210-895-1250-930","1080-1600-1120-1640"]): W.paste(Image.open(f"views/map-{f}-x10.png").convert("RGB"),(i*410,0))
W.save("scratch/tone2.png")
