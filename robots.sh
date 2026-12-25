#!/bin/bash
# frames and construction robots in the workshop by hand, until there are $1 made
F=${F:-/tmp/f}; A="--name assembling-machine-2"; q(){ $F carry "$@" $A 2>&1 | tail -1 | grep -o "[0-9]* [a-z-]* \(out\|into\)" | cut -d' ' -f1; }
m=0; while [ $m -lt ${1:-60} ]; do
 f=$(q flying-robot-frame 50 out @62,16); q electric-engine-unit 20 in @62,16 >/dev/null; q battery 40 in @62,16 >/dev/null; q steel-plate 20 in @62,16 >/dev/null; q electronic-circuit 60 in @62,16 >/dev/null
 [ "${f:-0}" -gt 0 ] && { q flying-robot-frame $f in @62,9 >/dev/null; q electronic-circuit $((2*f)) in @62,9 >/dev/null; }
 c=$(q construction-robot 50 out @62,9); if [ "${c:-0}" -gt 0 ]; then $F carry construction-robot $c in @8,8 --name roboport >/dev/null; m=$((m+c)); fi
 echo "$f $c $m"; sleep 1; done
