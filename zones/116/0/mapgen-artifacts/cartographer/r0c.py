import re
p='out/drawing.svg'; s=open('scratch/new.svg').read()
# side walls of floor-1
n=0
def fix(m):
    global n
    d=m.group(2)
    pts=re.findall(r'[\d.]+,[\d.]+',d)
    if pts[0]=='684,552': d='M667,550 L671,552 L681,550 L'+d[1:]; n+=1
    if pts[-1]=='684,552' : d=d+' L681,550 L671,552 L667,550'; n+=1
    if pts[0]=='684,536': d='M667,531 L682,534 L'+d[1:]; n+=1
    if pts[-1]=='684,536': d=d+' L682,534 L667,531'; n+=1
    return m.group(1)+d+'"'
s=re.sub(r'(<path id="wall-[^>]*? d=")([^"]*)"',fix,s)
assert n==2,n
def sides(fid,a,b):
    global s
    i=s.index(f'id="{fid}"'); j=s.index('\n',i)+1
    s=s[:j]+''.join(f'<path id="{k}" data-layer="walls" class="rm-s-trail" d="{d}"/>\n' for k,d in (a,b))+s[j:]
sides('floor-16',('wall-101','M973,417 L973,401'),('wall-102','M979,417 L979,401'))
sides('floor-21',('wall-103','M1343,941 L1360,941'),('wall-104','M1343,947 L1360,947'))
sides('floor-26',('wall-105','M1229,1407 L1229,1423'),('wall-106','M1235,1407 L1235,1423'))
open(p,'w').write(s)
