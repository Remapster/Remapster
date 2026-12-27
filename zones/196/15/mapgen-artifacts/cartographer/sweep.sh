P='M704,730 L704,742 L722,742 L722,730 Z'
try(){ sed "s|$1|$2|" scratch/base.svg > out/drawing.svg; ./mg compose 196/15 --preview >/dev/null 2>&1; echo "$(grep -o 'rm-clip-way-[0-9]*"' preview/map.svg | sort -u | wc -l)  $2"; }
try "$P" "M704,730 L704,742 L725,742 L725,730 Z"
try "$P" "M704,730 L704,742 L727,742 L727,730 Z"
try "$P" "M704,730 L704,742 L720,747 L724,736 Z"
try "$P" "M704,730 L704,742 L714,750 L723,742 Z"
try "$P" "M704,730 L714,730 L720,738 L720,750 L708,750 L708,746 L704,742 Z"
try "$P" "M704,730 L714,730 L720,738 L720,760 L708,760 L708,746 L704,742 Z"
try "$P" "M704,730 L714,731 L723,738 L725,752 L713,754 L711,745 L704,742 Z"
echo "north-east passage cut to 18 px:"
try "M1305,730 L1305,697 L1318,697 L1318,730 Z" "M1305,730 L1305,712 L1318,712 L1318,730 Z"
cp scratch/base.svg out/drawing.svg
