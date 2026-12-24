#!/bin/bash
cd /home/runner/factorio-toolkit; python -m fk game --sim --folder ${F:-.game/main} --file challenge/lua/state.lua x 2>&1
