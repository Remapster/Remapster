from PIL import Image
for i in range(1,11):
    im=Image.open(f"maps/{i}/views/sheet-map+gamemap-64-64-1984-1984-x1.png").convert("RGB")
    im.resize((im.width//2,im.height//2),Image.LANCZOS).save(f"scratch/s{i}.png")
