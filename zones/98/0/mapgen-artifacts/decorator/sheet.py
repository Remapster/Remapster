from PIL import Image
n=['q3_w','q3_e','q4_se','q4_nw','q5_s','q5_n','q0_w','q0_e','q1_w','q1_e','q2_w','q2_e']
for j in (0,6):
    s=Image.new('RGB',(1280,1440))
    for i,k in enumerate(n[j:j+6]):
        s.paste(Image.open(f'views/h_{k}.png').convert('RGB'),((i%2)*640,(i//2)*480))
    s.save(f'views/gates{j//6+1}.png')
