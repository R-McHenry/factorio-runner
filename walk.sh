#!/bin/bash
# walk.sh FOLDER X,Y...: the spider walks the points one after another (it opens the map as it goes), then home
F=$1; shift; cd "$(dirname $0)/.."
for p in "$@" -7,-31; do python -m fk game --sim --folder $F --file fk/library/spider.lua go $p > /dev/null
 for i in $(seq 40); do sleep 0.4; q=$(python -m fk game --sim --folder $F --file challenge/lua/spider.lua to=$p); echo "$q" | grep -q there && break; done; echo "$p: $q"; done
