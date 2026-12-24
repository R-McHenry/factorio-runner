from prog import *
import shop
NEW = [l.strip() for l in open("guns6.txt")]; MINE = [l.strip() for l in open("guns4.txt")]
P = lambda cs: "\n  ".join(f"paste gun-turret @{c} N force" for c in cs)
if __name__ == "__main__": open("s17b.plan", "w").write(f"""# the workshop without belts; a thousand rounds laid up, then the north taken back in one go
from s17a
{standing()}{shop.rules()}{shop.build()}game --file lua/queue.lua explosives space-platform-thruster planet-discovery-vulcanus logistic-system mining-productivity-2 landfill
request @4,-80 cargo-landing-pad space-science-pack=2000
[ when have firearm-magazine >= 500 and have roboport >= 1
  paste roboport @36,-200 N
  {P(MINE + NEW)}
  at +5s
  game --file ../spine/lua/arm.lua 5,-230,65,-145 firearm-magazine=20
  at +10m
  paste out/s16a.fkp @0,0 ghosts force
  at +6m
  {LIM.strip()}
  {SHELF.strip()}
  save s17c
]
on arm repeat 10m when have firearm-magazine >= 100 do game --file ../spine/lua/arm.lua 5,-230,65,-105 firearm-magazine=30
{LIM}{SHELF}{track('b2', [('roboport', 14, dict(steel_plate=45, iron_gear_wheel=45, advanced_circuit=45))] + PROG['b2'])}{programme(only=('b1','b3','b4','b5'), skip=('cargo-landing-pad','rocket-silo','space-platform-starter-pack','solar-panel','electric-furnace'))}
[ at +180m
  save s17b ]
end +181m
""")
