from PIL import Image
W=Image.new('RGB',(3*800,2*600))
for i in range(6): W.paste(Image.open(f'scratch/s{i+1}.png').convert('RGB').resize((800,600)),(i%3*800,i//3*600))
W.save('scratch/steps.png')
