# The real run, from nothing to the last leg

From the toolkit's folder, on a machine with the game:

    cd challenge
    bash ship/tries.sh                      # draws the ship: ship/out/ship.txt (whole) and stage1.txt (floor and power)
    python start/base.py                    # draws the pad: start/out/power.txt, silos.txt
    cp start/know25.json start/know.json    # the research given at the start (know16.json: the level of attempts 1 to 12)
    python start/make_kit.py                # counts the drawings and the spares: start/kit.lua, start/out/orders.json
    SPEED='[[0,1000],[0.5,300],[0.7,270],[0.8,250]]' bash start/real3.sh .game/NEW     # a NEW folder: the kit is only read there

`real3.sh` does what a player would: pastes the pad, waits, asks for a platform, pastes the floor, orders goods, hands coolant barrels in, pastes the ship,
wires the pumps' speed limit, sets the limits on the crushers' hands, departs, then flies half a minute of game time at a time (`real.py fly`), and at each stop
sets the speed for the place reached, tends the reactors (`tend.lua`) and writes a line. Every step can be given alone: `python start/real.py FOLDER STEP ...`.

`SPEED` is a list of [share of the last leg, km/s]; 1000 means full throttle (337 km/s); 0 means "steer by the sulfur in store" within `BAND` (200,270).

- `sulfur.lua S C`: limits of the carbon crushers. 700 and 2500 on the inner legs (carbon is fuel there), 1000 and 400 on the last leg, or the hub fills up and no ammunition can come in.
- `rockets.lua N`: rockets are made below N in store. 1000 on the pad, 0 on the inner legs, 2000 on the last leg.
- `real_first.sh`: the slower start of attempts 1 and 2 (eight silos).
- `carbon4a.lua`, `carbon4b.lua`: the fourth carbonic collector, put into attempt 9 in flight; the drawing has it now.
