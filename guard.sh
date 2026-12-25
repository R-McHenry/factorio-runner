#!/bin/bash
# watch over the coal plant: a boiler low on fuel gets rocket fuel from the store
F=${F:-/tmp/f}
while [ "$(date -u +%H%M)" -lt 0148 ]; do
 $F game --file /tmp/pz.lua 2>/dev/null | grep "^boiler" | while read _ p st _ n; do
  if [ "$n" -lt 6 ]; then y=${p#*,}; y=$(python3 -c "import math;print(math.floor($y))"); $F carry coal 20 in @-63,$y --name boiler >>/tmp/guard.log 2>&1; [ "$n" -lt 2 ] && $F carry rocket-fuel 3 in @-63,$y --name boiler >>/tmp/guard.log 2>&1; fi; done
 sleep 7
done
