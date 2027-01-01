from PIL import Image
n=["928_892","928_884","928_872","1288_864","1298_864","1310_864"]
W=Image.new("RGB",(1536,768))
for i,k in enumerate(n):
    im=Image.open(f"views/view_{k}_yaw0_pitch88_h8_ofzone.png").convert("RGB").resize((512,384))
    W.paste(im,((i%3)*512,(i//3)*384))
W.save("views/gates.png")
