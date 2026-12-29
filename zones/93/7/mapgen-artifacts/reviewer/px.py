from PIL import Image
im=Image.open('views/map-928-976-1060-1064-x8.png').convert('RGB')
for y in (1035,1040,1044,1048,1054):
    print(y,[(x,'%02x%02x%02x'%im.getpixel(((x-928)*8,(y-976)*8))) for x in (938,943,950,955,964,970,974,979,1004,1008,1014,1020,1026,1032,1037)])
