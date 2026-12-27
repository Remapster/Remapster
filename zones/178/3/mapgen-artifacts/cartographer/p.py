s=open('scratch/build.py').read()
old=s[s.index("            a=math.atan2"):s.index("arc=None\n        else")]
new='''            cx,cy=arc[1:]; T=2*math.pi
            a=math.atan2(prev[1]-cy,prev[0]-cx);b=math.atan2(p[1]-cy,p[0]-cx); span=(a-b)%T
            mids=sorted(((a-math.atan2(v,u))%T,(cx+u,cy+v)) for u,v in ((56,0),(0,56),(-56,0),(0,-56)))
            for q in [m for t,m in mids if .15<t<span-.15]+[p]:
                out.append(f'A{R},{R} 0 0 {int(my)} {q[0]},{Y(q[1])}')
            '''
open('scratch/build.py','w').write(s.replace(old,new))
