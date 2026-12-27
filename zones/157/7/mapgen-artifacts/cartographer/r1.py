s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("floor=wall+","pil='M974,974 C1007,962 1041,962 1074,974 C1086,1007 1086,1041 1074,1074 C1041,1086 1007,1086 974,1074 C962,1041 962,1007 974,974 Z'\nrev='M974,974 C962,1007 962,1041 974,1074 C1007,1086 1041,1086 1074,1074 C1086,1041 1086,1007 1074,974 C1041,962 1007,962 974,974 Z'\nfloor=wall+")
r("+P(pts[::-1])","+rev"); r("'walls',P(pts))","'walls',pil)")
r("'[MLHVAZ]|","'[MLHVACZ]|")
r("    elif c=='H':","    elif c=='C':\n      q=[]\n      while i<len(t) and t[i][-1].isdigit(): q.append(t[i]);i+=1\n      x,y=int(q[-2]),int(q[-1]);o.append('C'+' '.join(f'{q[j]},{q[j+1]}' for j in range(0,len(q),2)))\n    elif c=='H':")
r("M795,876 A57,57 0 0 1 775,832 ","M777,847 A57,57 0 0 1 775,832 ")
r("M815,841 A19,19 0 0 1 813,832 ","M813,832 ")
a=s.index("p('floor-3',"); b=s.index("\n",a)
s=s[:a]+"p('ledge-5',W,'walls','M775,832 H813'),"+s[b:]
open('scratch/build.py','w').write(s)
