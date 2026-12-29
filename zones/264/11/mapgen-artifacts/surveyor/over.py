import re,subprocess
from PIL import Image
s=open('views/walls-all.svg').read()
print(re.findall(r'<g id="[^"]*"',s))
im=Image.new('RGB',(2400,1200))
for i,t in enumerate(('ways','banks')):
    m=re.search(r'<g id="walls-%s".*?</g>'%t,s,re.S).group(0)
    extra=''.join(re.findall(r'<path[^>]*data-also="[^"]*%s[^>]*>'%t,s)) if t=='banks' else ''
    open('scratch/w.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048"><g fill="none" stroke="#e020c0">'+extra+'</g>'+m+'</svg>')
    subprocess.run(['rsvg-convert','scratch/w.svg','-o','scratch/w.png'],check=True)
    w=Image.open('scratch/w.png').convert('RGBA').crop((800,830,1300,1330)).resize((1200,1200),Image.LANCZOS)
    p=Image.open(f'views/{t}-tex-200-207.5-125-filter-dark.png').convert('RGBA').crop((34,34,1234,1234))
    p=Image.blend(p,Image.new('RGBA',p.size,'white'),.3); p.alpha_composite(w); im.paste(p.convert('RGB'),(1200*i,0))
im.save('views/over.png')
