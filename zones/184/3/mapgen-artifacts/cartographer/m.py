from PIL import Image
n=["view_1024_1281_yaw0_pitch-90_h41_of3","view_1024_1281_yaw0_pitch-90_h41_of2","view_1024_1281_yaw0_pitch-90_h41_ofzone","view_1024_1262_yaw180_pitch-60_h35_ofzone-filter-detail"]
o=Image.new("RGB",(1240,1240))
for i,x in enumerate(n): o.paste(Image.open(f"views/{x}.png").convert("RGB").resize((610,610)),(i%2*620,i//2*620))
o.save("scratch/m.png")
