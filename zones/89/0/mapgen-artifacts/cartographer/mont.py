from PIL import Image
import os
n=[k for k in ['hut','sky','skyrocks','fort','east','tower','gate','post'] if os.path.exists(f'views/v{k}.png')]
print(n)
im=Image.new('RGB',(1600,2240))
for i,k in enumerate(n):
    im.paste(Image.open(f'views/v{k}.png').convert('RGB').resize((800,560)),((i%2)*800,i//2*560))
im.save('scratch/views.png')
