import re
s=open('scratch/mk.py').read()
L=s.split('\n'); out=[]
for l in L:
    if '"op":"notfloor"' in l and ('e1+e2+lk' in l or 'ids":ls' in l or '"box"' in l):
        tail=']' if l.rstrip().endswith('}]') else ''
        if 'e1+e2+lk' in l:
            w='tops of door frames, wall ornaments, lamps, cornices and ceilings, 4 yalm and more over the floor of '
            for b,h,n in [([192,265,206.5,279],[-76,-50],'the octagon at F-9 (floor at -80)'),([192,297,206.5,311],[-76,-50],'the octagon at F-10 (floor at -80)'),([224,265,238.5,279],[-86,-60],'the octagon at G-9 (floor at -90)'),([224,297,238.5,311],[-86,-60],'the octagon at G-10 (floor at -90)'),([256,203,300.5,245],[-106,-70],'the hall at I-7 (floor at -110), with the back of its west wall'),([256.5,266,302.5,294],[-96,-70],'the hall at I-9 (floor at -100), with the top of its dividing wall')]:
                out.append(' '+repr({"op":"notfloor","box":b,"h":h,"why":w+n})+',')
        if tail: out[-1]=out[-1].rstrip(',')+tail
        continue
    out.append(l)
open('scratch/mk.py','w').write('\n'.join(out).replace('hall at H-7','hall at I-7').replace('behind the west wall at H-7','behind the west wall at I-7'))
