from hop import hop
open("s03.plan", "w").write(f"""# day 3: electric drills, a second furnace row, the first knot of makers
from s02
{open('ons.txt').read()}[ {hop('b5','transport-belt',iron_plate=10,iron_gear_wheel=10).strip()}
  game --file lua/limit.lua 25 31 transport-belt 200
  m: paste out/s03a.fkp @0,0 ghosts
  when made transport-belt >= 340
{hop('b5','underground-belt',iron_plate=20,transport_belt=10)}
  game --file lua/limit.lua 25 31 underground-belt 20
  when made underground-belt >= 12
{hop('b5','transport-belt',iron_plate=10,iron_gear_wheel=10)}
  game --file lua/limit.lua 25 31 transport-belt 200
  when built m
  save s03
  stop
]
end 55m
""")
