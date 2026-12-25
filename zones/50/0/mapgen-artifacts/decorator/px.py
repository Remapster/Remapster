from PIL import Image
g=Image.open('gamemap.webp').convert('RGB').resize((2048,2048),Image.BICUBIC)
def c(x,y): return g.getpixel((x+5,y+5))
for n,p in dict(big_n=(1210,950),off_n=(1108,776),nw_sq=(805,835),stall_n=(1061,826),st1=(720,1037),st2=(777,1037),st3=(718,1135),st4=(777,1135),st_s=(1092,1274),floor=(1120,870),floor2=(760,1100),porch=(1340,995),porch2=(1447,995),porch3=(1445,1190),fount=(1075,1070),fount_rim=(1060,1100),sea=(1050,700),land=(1200,720)).items(): print(n,c(*p))
