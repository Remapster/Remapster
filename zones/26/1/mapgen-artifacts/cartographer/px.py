from PIL import Image
im=Image.open('preview/map.png').convert('RGB'); k=im.width/2048
import statistics as st
for n,(x,y) in dict(low=(1262,1012),low_n=(1261,975),ramp_n28=(1303,885),ramp_n30=(1306,868),ramp_s28=(1303,1163),pit26=(1294,912),hall=(1272,900),hallN34=(1285,810),street=(1190,884),east=(1337,1010),ehall=(1350,870),ring=(935,1010),stair_top=(1040,970),stair_low=(1062,1065),stub8=(1243,820),stub9=(1350,823),stubd=(1407,1158),stubf=(1243,1229),shopstub=(1451,924),shopstub2=(1511,877),shop=(1470,870)).items():
    p=[im.getpixel((int((x+a)*k),int((y+b)*k))) for a in range(-1,2) for b in range(-1,2)]
    print(n,[round(st.median(c)) for c in zip(*p)])
