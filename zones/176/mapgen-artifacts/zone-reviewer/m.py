from PIL import Image
v=['maps/5/views/view_1000_1300_yaw180_pitch-10_h-7_ofzone','maps/5/views/view_768_1200_yaw90_pitch-15_h-7_ofzone','maps/4/views/view_1500_920_yaw90_pitch-10_h-16_ofzone','maps/2/views/view_1036_480_yaw0_pitch-20_h-22_ofzone','maps/4/views/view_925_1400_yaw90_pitch-20_h-42_ofzone','maps/4/views/view_1430_930_yaw130_pitch-20_h-14_ofzone','maps/1/views/view_1690_1700_yaw130_pitch-20_h-14_ofzone','maps/2/views/view_930_640_yaw270_pitch-20_h-16_ofzone','maps/5/views/view_1152_870_yaw180_pitch-5_low_ofzone']
s=Image.new('RGB',(2100,1575))
for i,p in enumerate(v):
    im=Image.open(p+'.png').convert('RGB').resize((700,525)).point(lambda x:min(255,int((x/255)**.6*255*1.2)))
    s.paste(im,(i%3*700,i//3*525))
s.save('scratch/m.png')
