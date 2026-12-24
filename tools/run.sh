#!/bin/bash
# run.sh PLAN [ROUNDS] [LINES]: play in the background, stop at a stall of STALL game minutes (12), show the last lines
cd /home/runner/factorio-toolkit; F=.game/main; LOG=$F/plays/$1.log
python -m fk sim status --folder $F 2>&1 | grep -q ": running" && { python -m fk sim stop --folder $F >/dev/null; sleep 1; }
python -m fk sim status --folder $F 2>&1 | grep -q "planner: running" || python -m fk sim start --folder $F >/dev/null
rm -f $LOG
python -m fk sim play challenge/$1.plan --folder $F --background $FRESH 2>&1 | grep -v "started in the background"
sleep 1
prev=0;t0=0
for i in $(seq 1 ${2:-22}); do sleep 2
  s=$(python -m fk sim status --folder $F 2>&1); echo "$s" | grep -q "ended at" && break
  n=$(wc -l <$LOG); t=$(echo "$s" | grep -oE 'tick [0-9]+' | tail -1 | cut -d' ' -f2)
  [ "$n" != "$prev" ] && { prev=$n; t0=$t; }
  [ -n "$t" ] && [ $((t-t0)) -gt $((${STALL:-12}*3600)) ] && { echo "STALLED at tick $t"; python -m fk sim stop --folder $F >/dev/null; sleep 1; break; }
done
grep -vE 'process|it never started' $LOG | cut -c1-230 | tail -${3:-25}
python -m fk sim status --folder $F | sed -n 1p | cut -c1-160
python -m fk alerts --sim --folder $F | grep -v process | cut -c1-300
