#!/bin/bash
# courier.sh SHIP LOAD: SHIP goes Nauvis -> Fulgora, takes LOAD (words for lua/cargo.lua, several rockets apart by /), back to Nauvis and on to Gleba once its rounds allow (while a play runs)
cd "$(dirname "$0")"; at() { ./fg lua where.lua </dev/null | grep "^$1 at" | sed 's/.* at \([a-z]*\) state 6.*mags \([0-9]*\).*/\1 \2/'; }
go() { while :; do set -- "$1" "$2" "$3" "$4"; r=$(at $1); p=${r% *}; m=${r#* }; [ "$p" = "$2" ] && [ "$m" -ge "$4" ] && ./fg lua hop.lua name=$1 from=$2 to=$3 carbon=40 ice=40 open=1 </dev/null | grep leaves && break; sleep .7; done; }
go $1 nauvis fulgora 1300; IFS=/ read -ra L <<< "$2"; for l in "${L[@]}"; do while :; do r=$(./fg lua cargo.lua surface=fulgora x=-61.5 y=-114.5 platform=$1 $l </dev/null); case "$r" in *"sent: true"*) echo "$r"; break;; esac; sleep .4; done; done
sleep 1.5; go $1 fulgora nauvis 600; go $1 nauvis gleba ${3:-1100}
