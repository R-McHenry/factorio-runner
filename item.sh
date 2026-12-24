#!/bin/bash
cd /home/runner/factorio-toolkit; python -m fk game --sim --folder ${F:-.game/main} --file challenge/lua/item.lua "$@" 2>&1
