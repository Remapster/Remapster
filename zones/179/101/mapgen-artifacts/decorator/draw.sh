set -e
a(){ ./mgpy svgq.py add "$1" "$2"; }
a gallery '<circle id="platform-ring" data-layer="landmarks" class="rm-s-detail" cx="1024" cy="798" r="32"/>'
a gallery '<circle id="platform-disc" data-layer="landmarks" class="rm-s-detail" cx="1024" cy="798" r="24"/>'
a gallery '<path id="platform-hexagon" data-layer="landmarks" class="rm-s-detail" d="M1024,789 L1032,793 L1032,803 L1024,807 L1016,803 L1016,793 Z M1024,789 L1024,774 M1032,793 L1045,786 M1032,803 L1045,810 M1024,807 L1024,822 M1016,803 L1003,810 M1016,793 L1003,786"/>'
a arena '<path id="arena-channels" data-layer="landmarks" class="rm-s-detail" d="M995,961 L995,999 L1007,1018 L1007,1102 M1053,961 L1053,999 L1041,1018 L1041,1102"/>'
a arena '<path id="arena-sign" data-layer="landmarks" class="rm-s-detail" d="M1024,981 L1027,984 L1027,995 L1024,998 L1021,995 L1021,984 Z M1024,961 L1024,975 M1024,1004 L1024,1026 M1002,990 L1016,990 M1032,990 L1046,990 M1013,978 L1018,981 M1035,978 L1030,981 M1013,1001 L1018,998 M1035,1001 L1030,998"/>'
a gallery '<use id="drop-east-bridge" data-layer="decorations" href="#rm-one-way" x="1141" y="888.5" width="56" height="20" transform="rotate(122 1163 899)"/>'
a gallery '<use id="drop-west-bridge" data-layer="decorations" href="#rm-one-way" x="863" y="888.5" width="56" height="20" transform="rotate(58 885 899)"/>'
