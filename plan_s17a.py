from prog import *
G = [l.strip() for l in open("guns6.txt")]; OLD = [l.strip() for f in ("guns4.txt", "guns5.txt") for l in open(f)]
if __name__ == "__main__": open("s17a.plan", "w").write(f"""# rounds: a bench makes them too, robots bring the old maker its plates; a line of guns between the north mine and the nest
from s16b
{standing()}[ when have firearm-magazine >= 60
  """ + "\n  ".join(f"paste gun-turret @{c} N" for c in OLD) + f"""
  at +2m
  when have firearm-magazine >= 200
  """ + "\n  ".join(f"paste gun-turret @{c} N\n  carry firearm-magazine 10 in @{c} --name gun-turret" for c in G) + f"""
  at +2m
  """ + "\n  ".join(f"carry firearm-magazine 10 in @{c} --name gun-turret" for c in G + OLD) + f"""
]
{LIM}{SHELF}{programme(skip=('cargo-landing-pad','rocket-silo','space-platform-starter-pack','solar-panel','electric-furnace'))}
[ at +60m
  save s17a
  at +120m
  save s17b ]
end +180m
""")
