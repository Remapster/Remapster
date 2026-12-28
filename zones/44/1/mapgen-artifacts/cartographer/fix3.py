s=open('scratch/draw.py').read()
s=s.replace("989,938 989,921","989,937 989,921").replace("997,928 997,938 999,939","997,928 997,937 999,939")
s=s.replace("wall('north-beach',deck,cls='rm-s-wall_built')","for part in (deck[3:10],deck[:4],deck[9:]):wall('north-beach',part,cls='rm-s-wall_built')")
open('scratch/draw.py','w').write(s)
