#!/bin/bash
# creep.sh N X,Y[@BOX]...: laser creep over the clusters named, one after the other (lua/creep.lua), a word every step
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game; N=$1; shift
for tt in "$@"; do t=${tt%%@*}; B=""; [ "$t" != "$tt" ] && B=" ${tt#*@}"; k=0; L=""
  while [ $k -lt ${TRIES:-45} ]; do
    R=$(timeout 60 python -m fk game --sim --folder .game/main --file challenge/lua/creep.lua " $t" $N ${B:+"$B"} | head -1); [ "$R" != "$L" ] && echo "$(date +%T) $t: $R"; L="$R"
    [ "$R" = CLEAR ] && break; sleep 6; k=$((k+1))
  done
done
echo done
