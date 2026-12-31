from PIL import Image
im=Image.open('gamemap.webp').convert('RGB');s=im.width/2048
for n,b in {'upper hall':(990,1035,1050,1075),'low hall':(1000,1118,1048,1136),'low sides':(975,1090,990,1110),'corridor':(890,935,902,960),'paper E':(1110,1040,1170,1080),'paper S':(1000,1160,1050,1200)}.items():
    c=im.crop([round((v+(4,8)[i%2])*s) for i,v in enumerate(b)]);p=list(c.getdata());print(n,[round(sum(q[k] for q in p)/len(p)) for k in range(3)])
