import subprocess,re,difflib
sp=lambda s:re.sub(r'>\s*<','>\n<',s).split('\n')
old=subprocess.run(['git','cat-file','blob','5de9620fa895a06fc343fabd95d5bda15dec895b'],capture_output=True,text=True).stdout
n=0
for l in difflib.unified_diff(sp(old),sp(open('map.svg').read()),lineterm='',n=0):
    print(l[:260]); n+=1
    if n>40: break
