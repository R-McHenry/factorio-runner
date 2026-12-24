#!/usr/bin/env bash
# As better modules come from the builder, they replace the plain ones, the most useful places first.  upmods.sh FOLDER
cd "$(dirname "$0")/.."; G="python -m fk game --sim --folder .game/$1 --file"
for job in heavy-oil-cracking:3:3 light-oil-cracking:3:3 coal-synthesis:3:6 chemical-science-pack:2:2 advanced-circuit:2:4 carbonic-asteroid-crushing:2:2 advanced-carbonic-asteroid-crushing:2:2 processing-unit:2:2 sulfuric-acid:3:3; do
 IFS=: read r c n <<< "$job"
 for k in $(seq 200); do h=$(challenge/see.sh $1 | grep -oE "productivity-module-2=[0-9]*" | cut -d= -f2); [ "${h:-0}" -ge $n ] && break; sleep 6; done
 $G challenge/lua/putmods.lua module=productivity-module-2 $r:$c; sleep 12
done
