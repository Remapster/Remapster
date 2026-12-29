import sys
from PIL import Image
f=["765_885_yaw0_pitch-5_low","900_1040_yaw270_pitch0_low","1005_985_yaw0_pitch-5_low","1130_840_yaw0_pitch5_low","925_1130_yaw90_pitch0_low","570_960_yaw90_pitch-30_low","775_900_yaw0_pitch-50_h100","900_1080_yaw0_pitch-55_h110"]
o=Image.new('RGB',(2048,1536*2//2*1+0))
o=Image.new('RGB',(2100,1580))
for i,n in enumerate(f):
    im=Image.open(f'views/view_{n}.png').convert('RGB').resize((700,525)); o.paste(im,(i%3*700,i//3*525))
o.save('views/sheet.png')
