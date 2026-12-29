#!/bin/bash
cp scratch/decor.start.svg out/decor.svg
add(){ x=$(awk "BEGIN{print $3-14.4}"); y=$(awk "BEGIN{print $4-48.6}"); ./mgpy svgq.py add $1 "<use id=\"tree-$2\" data-layer=\"decorations\" href=\"#rm-conifer\" x=\"$x\" y=\"$y\" width=\"28.8\" height=\"50.4\"/>"; }
add west-arena 1 771 981; add west-arena 2 762 1038
add middle-arena 3 901 1108; add middle-arena 4 1014 1176; add middle-arena 5 1088 1174
add east-arena 6 1203 1079; add east-arena 7 1220 1042
