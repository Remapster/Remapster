while read -r l; do echo "== $l"; ./mgpy measure.py profile $l 2>&1 | head -14 | cut -c1-600; done <<'L'
930 730 975 730
930 764 975 764
915 775 945 825
890 785 890 815
1098 830 1158 770
1080 740 1125 740
L
