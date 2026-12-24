from hop import hop
from stock import held
from common import *
guns = [l.strip() for l in open("guns.txt")]
ammo = "\n".join(f"on g{i} repeat 40m when time >= 4h45m do carry firearm-magazine 10 in @{c} --name gun-turret" for i, c in enumerate(guns))
open("s08.plan", "w").write(f"""# day 8: heavy and light oil, acid, blue circuits, electric engines, the first guns
from s07x
{ONS}{KEEP}{ammo}
{limits(a=(-24,2,'pipe',250), b=(-23,3,'pipe-to-ground',100), c=(-26,-11,'gun-turret',40), d=(-25,-10,'firearm-magazine',600))}[ when {held('s08', 's07')}
  warn "the parts are there"
{open('out/s08.decon').read()}
  at +100s
  paste out/s08a.fkp @0,0 ghosts
  at +5m
  save s08a
]
[ at 299m
  save s08x ]
end 300m
""")
