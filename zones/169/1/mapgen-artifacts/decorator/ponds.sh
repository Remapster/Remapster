set -e
p(){ ./mgpy svgq.py add $1 "<path id=\"$2\" class=\"rm-f-pond\" data-layer=\"water\" d=\"$3\"/>"; }
p north-canal pond-north-bridge "M987,787 L997,787 L997,813 L987,813Z"
p canal-ring pond-ring-bridge "M1115,915 L1125,915 L1125,941 L1115,941Z"
p south-canal pond-south-bridge "M1179,1043 L1189,1043 L1189,1069 L1179,1069Z"
p north-canal pond-sump-west "M919,731 L925,731 L925,741 L919,741Z"
p south-canal pond-sump-south "M1111,1115 L1117,1115 L1117,1125 L1111,1125Z"
