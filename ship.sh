#!/bin/bash
# ship.sh FOLDER PLATFORM ITEM=N ...: when the rocket is ready, fill its cargo from the network as a player would and send it to the platform
F=$1; P=$2; shift 2
exec 9> /tmp/silo.lock; flock 9          # one silo, several loaders: the station's feeder and a ship's
cd "$(dirname $0)/.."; G="python -m fk game --sim --folder $F --file challenge/lua/ship.lua"
for i in $(seq 100); do $G s=1 | grep -q "status 7" && break; sleep 1; done
n=0; for a in "$@"; do i=${a%=*}; c=${a#*=}; case $i in iron-plate|copper-plate|repair-pack|space-platform-foundation|firearm-magazine) z=100;; *) z=50;; esac   # each thing its own slots: orders given together all pick the first empty one
while [ $c -gt 0 ]; do k=$((c < z ? c : z)); python -m fk carry $i $k in @0,-55 --name rocket-silo --inventory rocket_silo_attached_cargo_unit --slot $n --sim --folder $F | cut -c1-60; c=$((c - k)); n=$((n + 1)); done; done
O=; k=0; for i in $(seq 60); do A=$($G s=1); ok=1; for a in "$@"; do echo "$A" | grep -qE "${a%=*} ${a#*=}(,|$)" || ok=0; done; [ $ok = 1 ] && break
  [ "$A" = "$O" ] && k=$((k + 1)) || k=0; O=$A; [ $k -ge 8 ] && break; sleep 0.4; done   # robots bring it, trip by trip; what the store lacks is not waited for
$G to=$P
