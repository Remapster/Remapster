# id group X Y K
a(){ python3 -c "
i,g,X,Y,K='$1','$2',float('$3'),float('$4'),float('$5')
f=lambda v:'%g'%round(v,1)
print('<use id=\"%s\" data-layer=\"decorations\" href=\"#rm-one-way\" x=\"%s\" y=\"%s\" width=\"%s\" height=\"%s\" transform=\"rotate(90 %g %g)\"/>'%(i,f(X-44*K),f(Y-21*K),f(112*K),f(40*K),X,Y))"; }
./mgpy svgq.py add west-shore "$(a arrow.north-neck west-shore 848 763 0.4)"
./mgpy svgq.py add north-shore "$(a arrow.east-ledge north-shore 1048 739 0.4)"
