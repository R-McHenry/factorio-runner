# The real run, step by step
`python ../ship/ship.py`, `python base.py`, `python make_kit.py` write the blueprints, `kit.lua` and `out/orders.json`. Then, from the toolkit's folder:

    python -m fk sim start --kickoff --kit challenge/start/kit.lua --folder .game/main      # a new folder: the kit is only read there
    R="python challenge/start/real.py .game/main"
    $R power; $R run 60s; $R silos; $R run 30s; $R platform; $R run 30s        # robots build the pad, a silo sends the starter pack
    $R order first; $R hull stage1; $R run 8m                                    # floor, bays, power plants
    $R barrels 8                                                                 # coolant wakes the plants
    $R order rest+raw; $R hull ship; $R run 8m; $R limit 300                     # everything else, pump wires, speed limit
    $R depart; $R fly 60s 300
