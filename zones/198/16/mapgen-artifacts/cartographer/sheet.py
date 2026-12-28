from PIL import Image
im=Image.new('RGB',(1500,1500))
for i,p in enumerate(['628_1120','778_1056','928_780','1012_1056','1056_716','1228_1184','1292_864','1568_1140','1484_1312']):
    im.paste(Image.open(f'views/view_{p}_yaw0_pitch-90_h14_ofzone.png').convert('RGB'),((i%3)*500,(i//3)*500))
im.save('views/pass.png')
