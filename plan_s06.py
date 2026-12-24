from hop import hop
from stock import held
from common import *
again = "\n".join(f"  when research {t}\n  at +5s\n  paste out/s06a.fkp @0,0 ghosts      # its machines take the new recipe" for t in ("oil-processing", "plastics", "sulfur-processing", "advanced-circuit", "chemical-science-pack"))
open("s06.plan", "w").write(f"""# day 6: oil, plastic, red circuits, engines, blue packs
from s05x
{ONS}{KEEP}[ paste out/s05a.fkp @0,0 ghosts      # poles and pumpjacks can be made now
  decon 17,27,17,27                      # the kit's last requester goes to the engines' steel
  when {held('s06', 's05', skip=('oil-refinery', 'chemical-plant', 'offshore-pump'))}
  warn "the parts are there"
{open('out/s06.decon').read()}
  at +60s
  paste out/s06a.fkp @0,0 ghosts
{again}
  warn "blue is known"
]
[ at 209m
  save s06x ]
end 210m
""")
