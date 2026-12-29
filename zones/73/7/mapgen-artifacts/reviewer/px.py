from PIL import Image
im=Image.open('views/map-960-832-1088-960-x8.png').convert('RGB')
for x in (975,983,1000,1012,1040,1050,1060,1070,1075):
    print(x,[(y,im.getpixel(((x-960)*8,int((y-832)*8)))) for y in (840,850,860,865,866,870,871,872,874,878,890,910)])
