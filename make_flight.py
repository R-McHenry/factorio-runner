"""flight.plan: a free bench flight of the freighter to Fulgora and back, to see what she loses. python make_flight.py LEVEL(damage and speed) TURRETS(spare)"""
import sys
lv, sp = int(sys.argv[1]), int(sys.argv[2])
open("flight.plan", "w").write(f"""# BENCH, free: the freighter to Fulgora and back with damage and firing speed {lv}, {sp} spare turrets
from mid3
on sky repeat 2m when ghosts >= 0 do game --file lua/shipsee.lua name=swallow
[ game --file lua/bench_ride.lua
  game --file lua/bench_know.lua physical-projectile-damage {lv}
  game --file lua/bench_know.lua weapon-shooting-speed {lv}
  at +5s
  game --file ../spine/out/swallow_floor.lua surface=platform-2
  at +5s
  game --file lua/bench_floor.lua platform-2
  sw: paste ../spine/out/swallow.fkp @0,0 ghosts on platform-2
  at +5s
  game --file lua/build.lua platform-2
  game --file ../spine/lua/meter.lua surface=platform-2
  game --file lua/bench_hold.lua name=swallow speed-module=2 firearm-magazine=1700 ice=150 iron-plate=2000 cargo-bay=2 gun-turret={sp} transport-belt=60 inserter=10 fast-inserter=20 long-handed-inserter=6 space-platform-foundation=200 pipe=20 repair-pack=100
  at +8m
  game --file ../spine/lua/route.lua name=swallow nauvis:ice>100,quiet>300 fulgora:quiet>60
]
end +50m
""")
