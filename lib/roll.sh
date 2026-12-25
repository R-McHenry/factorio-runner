# a rolling save, only while the power is on (a save of a blackout is worth nothing), the name kept in order
[ $(/tmp/p lib/pow.py | grep -o "GIVES [0-9]*" | head -1 | cut -d' ' -f2) -gt 20 ] && /tmp/p lib/g.py save roll$(( $(cat /tmp/rollno 2>/dev/null || echo 0) % 5 )) && echo $(( $(cat /tmp/rollno 2>/dev/null || echo 0) + 1 )) > /tmp/rollno || echo "!!! no save: power low"
