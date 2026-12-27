from PIL import Image
for t in ("ruins","stairway"):
    im=Image.open(f"views/walls-all-{t}.png").convert("RGB"); k=1200/512
    im.crop([int(34+k*v) for v in (238,222,322,306)]).resize((1300,1300)).save(f"views/crop-{t}.png")
