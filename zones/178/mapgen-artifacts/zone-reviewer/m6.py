from PIL import Image
import json
W=Image.new('RGB',(3*800,2*600))
for i in range(5): W.paste(Image.open(f'scratch/q{i+1}.png').convert('RGB').resize((800,600)),(i%3*800,i//3*600))
W.save('scratch/spir.png')
