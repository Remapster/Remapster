import re
from PIL import Image
for t in ("ground","lofts"):
    i=Image.open(f"views/walls-all-{t}.png").convert("RGB"); s=1200/512
    i.crop((34+int(170*s),34+int(188*s),34+int(296*s),34+int(338*s))).resize((1180,1404),Image.LANCZOS).save(f"scratch/w-{t}.png")
