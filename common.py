RESEARCH = "logistics logistic-science-pack steel-processing automation-2 electric-energy-distribution-1 engine fluid-handling oil-gathering advanced-material-processing gun-turret plastics sulfur-processing advanced-circuit chemical-science-pack stone-wall military fast-inserter flammables battery concrete research-speed-1 advanced-oil-processing lubricant electric-engine robotics construction-robotics logistic-robotics low-density-structure processing-unit rocket-fuel advanced-material-processing-2 rocket-silo research-speed-2 mining-productivity-1 solar-energy modules speed-module worker-robots-speed-2 military-2 military-science-pack logistics-2 bulk-inserter physical-projectile-damage-1 physical-projectile-damage-2 physical-projectile-damage-3 weapon-shooting-speed-1 weapon-shooting-speed-2 weapon-shooting-speed-3 research-speed-3 productivity-module mining-productivity-2 electric-energy-accumulators uranium-mining utility-science-pack landfill inserter-capacity-bonus-1 electric-energy-distribution-2 radar laser"
KEEP = f"on study repeat 6m when time >= 6m do research {RESEARCH}\n"      # (an `alert` condition has the play look the whole base over, again and again: it made a play five times slower)
ONS = open("ons.txt").read()
def clean(name, paste):
    """Order out what fresh_now.py found, then lay the same drawing again."""
    return f"""{open(f'out/{name}.decon').read()}
  at +110s
  {name}: paste out/{paste}.fkp @0,0 ghosts
  at +4m
"""
def limits(**k): return "".join(f"game --file lua/limit.lua {v[0]} {v[1]} {v[2]} {v[3]}\n" for v in k.values())

# the knots' shelves, set again after every paste (a paste puts the drawing's smaller numbers back)
LIM = limits(a=(0,35,"transport-belt",2000), b=(24,43,"underground-belt",300), c=(24,41,"splitter",50), d=(1,36,"inserter",300), e=(-24,2,"pipe",300), f=(-23,3,"pipe-to-ground",150), g=(-25,3,"long-handed-inserter",100), h=(0,37,"assembling-machine-1",40), i=(-1,36,"electric-mining-drill",40), j=(23,42,"stone-furnace",48), k=(-26,-9,"assembling-machine-2",50))
