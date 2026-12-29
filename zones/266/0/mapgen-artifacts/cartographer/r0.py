import re
P='out/drawing.svg';t=open(P).read()
def tag(i): 
    m=re.search(r'<path id="%s"[^>]*/>'%re.escape(i),t); assert m,i; return m.group(0)
def rep(i,f):
    global t; a=tag(i); b=f(a); assert a!=b,i; t=t.replace(a,b)
# hills nobody can walk onto: floor out, outline full
for i in ('floor-19','floor-24','floor-25','floor-26','floor-39'):
    t=t.replace(tag(i)+'\n','')
for i in ('wall-1','wall-6','wall-101','wall-12','wall-4','wall-7','wall-31','wall-32','wall-t53d4d','wall-tc7184'):
    rep(i,lambda a:a.replace(' data-unreached="1"',''))
setd=lambda d:(lambda a:re.sub(r' d="[^"]*"',' d="%s"'%d,a))
# rock on the terrace in K-6
rock='M1333,787 L1330,793 L1330,800 L1335,805 L1339,815 L1347,815 L1353,809 L1359,804 L1362,798 L1360,784 L1350,781 L1340,782 Z'
rep('floor-15',lambda a:a.replace(' Z"/>',' Z '+rock+'"/>'))
def add(after,s):
    global t; a=tag(after); t=t.replace(a,a+'\n'+s)
add('wall-18','<path id="wall-t03163" class="rm-s-wall" data-layer="walls" d="%s"/>'%rock)
# pit: ledge beside it, mouth of the home point cave
rep('wall-t67803',setd('M876,813 L881,806 L881,799 L867,767 L835,753 L823,754 L803,764 L797,766 L781,799 L782,812 L792,832 L794,838 L820,850 L837,849 L842,839 L851,829 L862,822 Z'))
add('wall-t67803','''<path id="floor-40" class="rm-f-floor_field" data-layer="floor-L0" d="M837,849 L845,846 L852,835 L872,829 L876,813 L862,822 L851,829 L842,839 Z"/>
<path id="wall-102" class="rm-s-wall" data-layer="walls" d="M837,849 L845,846 L852,835 L858,833"/>
<path id="wall-103" class="rm-s-wall" data-layer="walls" d="M870,830 L872,829 L876,813"/>''')
# hollow of the home point
rep('wall-1',lambda a:setd('M966,827 L970,796 L978,784 L992,779 L1006,785 L1015,800 L1018,825 L1012,850 L1000,861 L984,860 L972,850 L970,842')(a.replace(' data-pit="1"','')))
add('floor-3','<path id="floor-41" class="rm-f-floor_field" data-layer="floor-L0" d="M966,827 L970,796 L978,784 L992,779 L1006,785 L1015,800 L1018,825 L1012,850 L1000,861 L984,860 L972,850 L970,842 L966,830 Z"/>')
n='870,830 869,876 881,893 911,893 924,876 922,862 928,842 945,829 966,827'.split()
s='858,833 858,874 864,893 884,908 908,908 925,897 932,884 935,866 932,859 945,843 970,842'.split()
add('wall-51','''<path id="floor-42" class="rm-f-paper" data-layer="floor-L0" d="M%s Z"/>
<path id="wall-104" class="rm-s-trail" data-layer="walls" d="M%s"/>
<path id="wall-105" class="rm-s-trail" data-layer="walls" d="M%s"/>'''%(' L'.join(n+['966,830']+s[::-1]),' L'.join(n),' L'.join(s)))
open(P,'w').write(t)
