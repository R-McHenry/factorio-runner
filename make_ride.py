"""ride.plan: a rehearsal on a free bench of the voyage as grow11 has it, cut out of that plan itself, so what is tried is what will be played."""
from make_cargo import T1, T2
s = open("grow11.plan").read()
a = s.index("  game --file lua/duty.lua off"); b = s.index("\n]", s.index("trip=3\n")) 
beats = "".join(l + "\n" for l in s.split("\n") if l.startswith(("on boardf", "on upf", "on downf", "on landf")))
hold = lambda T: " ".join(f"{k}={v}" for k, v in T.items())
ride = s[a:b].replace("  when made recycler >= 16\n", "  at +2m\n")
second = f"  game --file lua/bench_hold.lua name=swallow {hold(T2)}\n"
ride = ride.replace("  game --file lua/spider.lua go -120", second + "  game --file lua/spider.lua go -120").replace("save camp", "save rcamp")
open("ride.plan", "w").write(f"""# REHEARSAL, free: the ride to Fulgora (written by make_ride.py from grow11.plan)
from mid3
on look repeat 5m when ghosts >= 0 do game --file lua/f_look.lua
on sky repeat 5m when ghosts >= 0 do game --file lua/space.lua
[ game --file lua/bench_ride.lua
  at +5s
  game --file ../spine/out/swallow_floor.lua surface=platform-2
  at +5s
  game --file lua/bench_floor.lua platform-2
  sw: paste ../spine/out/swallow.fkp @0,0 ghosts on platform-2
  at +5s
  game --file lua/build.lua platform-2
  game --file ../spine/lua/meter.lua surface=platform-2
  game --file lua/bench_hold.lua name=swallow {hold(T1)} firearm-magazine=1700 ice=150 iron-plate=1500 speed-module=4
  game --file ../spine/lua/route.lua name=swallow home=firearm-magazine<600 nauvis:loaded,firearm-magazine>1600,ice>100,spidertron>0 fulgora:quiet>36000
{ride}
]
{beats}end +240m
""")
