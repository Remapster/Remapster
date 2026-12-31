from PIL import Image
a=[Image.open(f'views/{n}.png').convert('RGB') for n in('zend','m101')]
o=Image.new('RGB',(2048,768));o.paste(a[0],(0,0));o.paste(a[1],(1024,0));o.save('views/two.png')
