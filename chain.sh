#!/bin/bash
# chain.sh FOLDER PLAN...: play plans one after another, each from the save the one before it made; stops at the first that fails
F=$1; shift
for p in "$@"; do
  python -m fk sim play challenge/$p.plan --fresh --folder $F > /tmp/chain-$(basename $F).log 2>&1
  tail -3 /tmp/chain-$(basename $F).log | grep -q "stopped by line" || { echo "$p ended badly"; tail -3 /tmp/chain-$(basename $F).log; exit 1; }
done
echo chain done
