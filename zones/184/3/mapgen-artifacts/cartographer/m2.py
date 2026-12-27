from PIL import Image
n=["view_1024_1281_yaw0_pitch-90_h36_of2","view_1024_1281_yaw0_pitch-90_h51_of2","view_1024_1281_yaw0_pitch-90_h36_ofzone","view_1024_1230_yaw180_pitch-8_h32.8_ofzone"]
o=Image.new("RGB",(1210,1210))
for i,x in enumerate(n): o.paste(Image.open(f"views/{x}.png").convert("RGB"),(i%2*610,i//2*610))
o.save("scratch/m2.png")
