import sys
from PIL import Image
b='maps/'
f=['15/views/view_912_576_yaw270_pitch0','16/views/view_912_576_yaw270_pitch0','15/views/view_1002_576_yaw90_pitch-35','16/views/view_1002_576_yaw90_pitch-35','1/views/view_1024_864_yaw0_pitch0','1/views/view_1024_1140_yaw180_pitch0']
o=Image.new('RGB',(1800,2000))
for i,n in enumerate(f):
  im=Image.open(b+n+'_low_ofzone.png').convert('RGB');im.thumbnail((890,490));o.paste(im,((i%2)*900,(i//2)*500))
o.save('scratch/n.png')
