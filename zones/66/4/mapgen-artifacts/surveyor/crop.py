from PIL import Image
for t in ("grounds","under-bridges"):
    im=Image.open(f"views/walls-all-{t}.png"); s=1200/512
    im.crop([int(34+c*s) for c in (203,187,325,322)]).resize((1220,1350),3).save(f"views/crop-{t}.png")
