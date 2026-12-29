from PIL import Image
import glob
for out,ks in(("a",["e7","j11","h4","g7"]),("b",["k8","k10","h8","l12"])):
    im=[Image.open(glob.glob(f"{k}/sheet*.png")[0]).convert("RGB") for k in ks]
    W=max(im[0].width+im[1].width,im[2].width+im[3].width);h=max(im[0].height,im[1].height)
    s=Image.new("RGB",(W,h+max(im[2].height,im[3].height)))
    s.paste(im[0],(0,0));s.paste(im[1],(im[0].width,0));s.paste(im[2],(0,h));s.paste(im[3],(im[2].width,h));s.save(f"m_{out}.png")
