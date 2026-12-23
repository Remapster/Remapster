from PIL import Image
import glob
fs=["920_1056_yaw0_pitch-89_h14_ofzone","1000_1058_yaw270_pitch0_h4_ofzone","930_928_yaw90_pitch-10_h21_ofzone","1056_1040_yaw180_pitch0_h5_ofzone","1225_992_yaw90_pitch-5_h20_ofzone","972_1015_yaw0_pitch-10_h20","985_1058_yaw225_pitch-10_h21"]
o=Image.new("RGB",(2048,1536))
for i,f in enumerate(fs): o.paste(Image.open(f"views/view_{f}.png").convert("RGB").resize((680,510)),((i%3)*684,(i//3)*512))
o.save("scratch/m.png")
