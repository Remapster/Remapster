from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,p in dict(north=(800,700),mid=(960,1150),hair=(1115,985),bend=(1155,995),ne=(1286,1000),ne2=(1280,1100),ne3=(1270,1140),i8d=(1220,1022),lowjn=(1150,1250),sw=(690,1500),west=(690,1200),fall=(490,1340),south=(1030,1560),se=(1200,1410),shelf=(757,875),exit=(1300,1535),hill=(900,640),easttun=(1070,640)).items():
    b=im.crop((p[0]-66,p[1]-66,p[0]-61,p[1]-61)).resize((1,1),Image.BOX).getpixel((0,0)); print(n,p,'#%02x%02x%02x'%b)
