from PIL import Image
n=['1057_544','920_770','924_990','1056_1110','1084_1248','770_1440']
W=Image.new('RGB',(1830,1220))
for i,k in enumerate(n): W.paste(Image.open(f'views/view_{k}_yaw0_pitch-90_h90_ofzone.png').convert('RGB').resize((600,600)),(i%3*610,i//3*610))
W.save('scratch/m.png')
