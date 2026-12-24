RESEARCH = "logistics logistic-science-pack steel-processing automation-2 electric-energy-distribution-1 engine fluid-handling oil-gathering advanced-material-processing gun-turret plastics sulfur-processing advanced-circuit chemical-science-pack stone-wall military fast-inserter flammables battery concrete research-speed-1 advanced-oil-processing lubricant electric-engine robotics construction-robotics logistic-robotics low-density-structure processing-unit rocket-fuel advanced-material-processing-2 rocket-silo research-speed-2 mining-productivity-1 logistics-2 solar-energy bulk-inserter electric-energy-accumulators utility-science-pack uranium-mining military-science-pack modules productivity-module worker-robots-speed-2 research-speed-3 speed-module mining-productivity-2 landfill"
KEEP = f"on study repeat 1m when alert no-research do research {RESEARCH}\n"
ONS = open("ons.txt").read()
def clean(name, paste):
    """Order out what fresh_now.py found, then lay the same drawing again."""
    return f"""{open(f'out/{name}.decon').read()}
  at +110s
  {name}: paste out/{paste}.fkp @0,0 ghosts
  at +4m
"""
def limits(**k): return "".join(f"game --file lua/limit.lua {v[0]} {v[1]} {v[2]} {v[3]}\n" for v in k.values())
