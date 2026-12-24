"""Stage 8: the silo, a small station that makes white packs beside its hub, the landing pad."""
from gen import *
from s04 import A2
P="passive-provider-chest"
if __name__=="__main__":
    l=L("silo"); l.add("rocket-silo",50,12,"N",recipe="rocket-part")
    for y in (10,12,14): l.hand(45,y,"W"); l.add("steel-chest",44,y)
    l.pole(45,8); l.pole(45,11); l.save()
    l=L("pad"); l.add("cargo-landing-pad",20,2,"N"); l.save()
    s=Ship("station")
    # hub cells -4..3. North side: two crushers; south side: the pack makers; east and west: collectors, panels
    s.hub(-2,-5,"S",only=["carbonic-asteroid-chunk"],when=("carbon","<",100)); s.add("crusher",-1,-7,"N",recipe="carbonic-asteroid-crushing"); s.hub(-1,-5,"N")
    s.hub(1,-5,"S",only=["oxide-asteroid-chunk"],when=("ice","<",100)); s.add("crusher",2,-7,"N",recipe="oxide-asteroid-crushing"); s.hub(2,-5,"N")
    for x in (-3,1):
        s.hub(x-1,4,"N",when=("space-science-pack","<",1500)); s.add(A2,x,6,recipe="space-science-pack"); s.hub(x,4,"S")
    s.add("asteroid-collector",6,-1,"E",**{"chunk-filter":["carbonic-asteroid-chunk","oxide-asteroid-chunk"]})
    s.hub(4,-1,"E",only=["carbonic-asteroid-chunk"],when=("carbonic-asteroid-chunk","<",5)); s.hub(4,0,"E",only=["oxide-asteroid-chunk"],when=("oxide-asteroid-chunk","<",5))
    s.add("asteroid-collector",-7,-1,"W",**{"chunk-filter":["carbonic-asteroid-chunk","oxide-asteroid-chunk"]})
    s.hub(-5,-1,"W",only=["carbonic-asteroid-chunk"],when=("carbonic-asteroid-chunk","<",5)); s.hub(-5,0,"W",only=["oxide-asteroid-chunk"],when=("oxide-asteroid-chunk","<",5))
    for x,y in ((5,-6),(-4,-7),(5,6),(-6,6)): s.add("solar-panel",x,y)
    for p in ((0,-5),(4,-4),(-5,-4),(4,4),(-1,4),(-5,4),(4,1),(-5,1)): s.pole(*p)
    s.save()
    plan("s08",'''# Stage 8: the silo, the first platform and white packs.
from s07
on keep repeat 1m when alert no-research do research rocket-silo electric-energy-accumulators solar-energy modules quality-module research-speed-1 research-speed-2 advanced-material-processing-2
on acid repeat 1h when alert no-material chemical-plant do carry sulfur 200 in @42,-28
[
  when research rocket-silo
  {{mk('rocket-silo',1,hand='fast-inserter',steel_plate=200,concrete=200,processing_unit=50,electric_engine_unit=50,pipe=100)}}
  a: paste out/silo.fkp @0,0 ghosts force
  {{mk('space-platform-foundation',170,hand='fast-inserter',steel_plate=200,copper_cable=100)}}
  {{mk('space-platform-starter-pack',1,hand='fast-inserter',steel_plate=20,processing_unit=20,space_platform_foundation=60)}}
  when built a
  save s08a
]
end +600m
''')
