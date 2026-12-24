"""writes the plans of the freighters: load NAME (bare hub: everything but the floor, then the floor) and what each carries"""
SHIP = "gun-turret=12:12 transport-belt=24:24 splitter=1:1 underground-belt=2:2 fast-inserter=4:4 long-handed-inserter=3:3 accumulator=3:3 crusher=2:2 asteroid-collector=3:3 chemical-plant=3:3 pump=1:1 thruster=1:1 repair-pack=50:50 ice=100:100"
def load(plan, name, frm, packs, cargo, mags, first=75, more="", extra=""):
    bill = f"{SHIP} {cargo} firearm-magazine={mags}:100"
    open(plan + ".plan", "w").write(f"""# {name} is loaded into her bare hub: the floor last, for a bare hub loses two tiles a minute; ice too, for without it she cannot leave
from {frm}
game --file ../fk/library/platform.lua create name={name} planet=fulgora
[ decon -23,-113,-23,-113
  at +1m
  paste out/_m_bay.fkp @0,0 ghosts
]
[
  when used space-platform-starter-pack >= {packs}
  game --file lua/bay_floor.lua name={name}
  paste out/freighter_bay.fkp @0,0 ghosts on platform-{packs-1}        # twenty slots more
  game --file lua/ask.lua hub={name} space-platform-foundation=50:50 {bill}
  asked: warn "the hub is asked for everything but the floor"
  at +{first}m
  game --file lua/ask.lua hub={name} space-platform-foundation=450:50 {bill}
  at +20m
  game --file lua/held.lua name={name}
  save {plan}
]
on held repeat 5m when done asked do game --file lua/held.lua name={name}
{extra}end +2400m
""")
load("p18", "robin", "p17b", 3, "inserter=46:46 medium-electric-pole=36:36 solar-panel=12:12 assembling-machine-2=6:6 electric-furnace=4:4 pipe=20:20 processing-unit=260:260 electric-engine-unit=200:200 low-density-structure=60:60 rocket-fuel=60:60 requester-chest=8:8 passive-provider-chest=8:8 logistic-robot=30:30 automation-science-pack=600:600 logistic-science-pack=600:600 chemical-science-pack=600:600", 1700, first=85)
