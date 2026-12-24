"""Stage 6: research to logistic robotics, then provider chests from the mall."""
from gen import *
if __name__=="__main__":
    l=L("cable"); l.hand(15,26,"E",limit=("copper-cable",400)); l.save()
    plan("s06",'''# Stage 6: blue research up to logistic robotics; what stage 7 is built of.
from s05
on keep repeat 1m when alert no-research do research concrete advanced-oil-processing lubricant electric-engine robotics logistic-robotics
[
  paste out/cable.fkp @0,0 ghosts
  {{mk('storage-tank',8)}}
  {{mk('assembling-machine-2',12)}}
  {{mk('chemical-plant',12)}}
  {{mk('pipe-to-ground',50)}}
  {{mk('steel-chest',40)}}
  research electric-energy-distribution-1
  {{mk('iron-stick',200)}}
  when research electric-energy-distribution-1
  {{mk('medium-electric-pole',60)}}
  when research logistic-robotics
  {{mk('passive-provider-chest',30)}}
  save s06
  stop
]
end +300m
''')
