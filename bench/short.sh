# works.py's lines cut down to what matters for the hull
sed 's/ | rnd:\([0-9]*\)(\([^)]*\)) rkt:\([0-9]*\)(\([^)]*\)) mag:\([0-9]*\)(\([^)]*\)).*cab:[^|]*/ rnd \1 \2 rkt \3 \4 mag \5 \6 /' | cut -c1-${1:-230}
