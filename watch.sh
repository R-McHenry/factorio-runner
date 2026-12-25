#!/bin/bash
# rounds kept in the guns of the west, north and home while a play runs; new robots into a port
F=${F:-/tmp/f}
while [ "$(date -u +%H%M)" -lt 0148 ]; do
 for b in -170,60,-60,115 -110,-60,-60,59 -59,-115,65,-60 -5,-240,65,-116 -59,-59,84,115; do $F game --file ../spine/lua/arm.lua $b firearm-magazine=${R:-20} >>/tmp/watch.log 2>&1; done
 n=$($F game --file lua/chests.lua construction-robot|grep ^net | cut -d' ' -f3); [ "${n:-0}" -gt 0 ] && $F carry construction-robot $n in @8,8 --name roboport >/dev/null 2>&1
 sleep 25
done
