ml(){ echo "== $*"; ./mgpy measure.py line "$@" 2>&1 | head -40; }
ml 928 850 928 950; ml 945 832 992 832; ml 992 832 992 797; ml 1050 960 1184 960; ml 1184 1045 1184 1088; ml 1184 1088 1070 1088; ml 928 1100 928 1152; ml 928 1152 880 1152; ml 965 990 1010 990; ml 1020 1050 1020 1010
./mg view 275 7 --at 928,935 --yaw 0 --pitch -20
./mg view 275 7 --at 1100,960 --yaw 90 --pitch -20
./mg view 275 7 --at 1010,1005 --yaw 270 --pitch -10
./mg view 275 7 --at 975,1040 --yaw 45 --pitch -25
./xi crop 275 7 900,850 960,950 --zoom 10 --maps texture --filter detail
