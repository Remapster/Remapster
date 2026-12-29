from PIL import Image,ImageDraw
P=[(859,1014),(1026,859),(1048,1032),(1086,894),(1093,1077),(1154,1095),(909,894)]
A=Image.new("RGB",(1540,1160));B=Image.new("RGB",(1910,2200))
for i,(x,y) in enumerate(P):
    v=Image.open(f"views/view_{x-14}_{y+10}_yaw54_pitch10_low-filter-dark.png").convert("RGB").resize((512,384))
    ImageDraw.Draw(v).text((5,5),f"{x},{y}",fill="red"); A.paste(v,((i%3)*513,(i//3)*386))
    s=Image.open(f"views/sheet-texture.grounds+height-overlay.grounds-{x-20}-{y-20}-{x+20}-{y+20}-x10-filter-dark.png").convert("RGB")
    B.paste(s,((i%2)*955,(i//2)*548))
A.save("scratch/v.png");B.save("scratch/s.png")
