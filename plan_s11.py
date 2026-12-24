from prog import *
from stock import held
if __name__ == "__main__": open("s11.plan", "w").write(f"""# day 11: iron from the far west; two more makers of blue circuits
from s10d
{standing()}{LIM}[ when {held('s11', 's10')}
  warn "the parts are there"
{open('out/s11.decon').read()}
  paste out/s11port.fkp @0,0 ghosts
  at +110s
  paste out/s11a.fkp @0,0 ghosts
  at +8m
  {LIM.strip()}
  {SHELF.strip()}
  save s11a
]
{programme(skip=('cargo-landing-pad',))}
[ at +239m
  save s11x ]
end +240m
""")
