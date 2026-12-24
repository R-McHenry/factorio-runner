"""Stage 6: research to logistic robotics, then provider chests from the mall."""
from gen import *
if __name__=="__main__":
    plan("s06",'''# Stage 6: blue research up to logistic robotics; what stage 7 is built of.
from s05
on keep repeat 1m when alert no-research do research concrete advanced-oil-processing lubricant electric-engine robotics logistic-robotics
[
  {{mk('storage-tank',8,steel_plate=20)}}
  {{mk('assembling-machine-2',12,steel_plate=20,assembling_machine_1=8)}}
  {{mk('chemical-plant',12,steel_plate=20,pipe=20)}}
  {{mk('pipe-to-ground',50,pipe=40)}}
  {{mk('steel-chest',40,steel_plate=40)}}
  {{mk('medium-electric-pole',60,steel_plate=40,copper_plate=60)}}
  when research logistic-robotics
  {{mk('passive-provider-chest',30,steel_chest=20,advanced_circuit=10)}}
  save s06
]
end +300m
''')
