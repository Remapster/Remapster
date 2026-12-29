set -e
a(){ ./mgpy svgq.py add "$1" "$2"; }
i=1; for y in 918 923 928 933 938; do a middle-corridor "<path id=\"stairs-$i\" data-layer=\"stairs\" class=\"rm-s-stair\" d=\"M1018,$y L1030,$y\"/>"; i=$((i+1)); done
t(){ a $1 "<circle id=\"teleporter-$2\" data-layer=\"landmarks\" class=\"rm-s-decoration\" cx=\"$3\" cy=\"$4\" r=\"9\"/>"; a $1 "<circle id=\"teleporter-$2-inner\" data-layer=\"landmarks\" class=\"rm-s-decoration\" cx=\"$3\" cy=\"$4\" r=\"5\"/>"; }
t north-chamber north 1024 864
t west-chamber west 960 928
t east-chamber east 1088 928
t great-hall hall-west 981 1034
t great-hall hall-east 1066 1034
o(){ a great-hall "<use id=\"drop-$1\" data-layer=\"decorations\" href=\"#rm-one-way\" x=\"$3\" y=\"1038.35\" width=\"72.8\" height=\"26\" transform=\"rotate(90 $2 1052)\"/>"; }
o west 995 966.4
o east 1055 1026.4
