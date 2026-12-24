import make_boot; make_boot.build()
from make_boot import box
dc = lambda n: "decon %d,%d,%d,%d" % box[n]
open("grow3.plan", "w").write(f"""# Growth, part three: copper into the network, the mall's west half, and the pits taken up.
from metal
on crawl repeat 5s when ghosts >= 0 do game --file lua/crawl.lua
on keep repeat 20s when alert no-research do research logistics logistic-science-pack steel-processing
[ paste out/tap_cu.fkp @0,0 ghosts
  paste out/smelt_c0b.fkp @0,0 ghosts
  {dc('kiln2')}
  paste out/a_cable.fkp @0,0 ghosts
  when have copper-plate >= 100
  paste out/a_poles.fkp @0,0 ghosts
  {dc('belts')}
  paste out/a_maker.fkp @0,0 ghosts
  when have assembling-machine-1 >= 10
  game --file lua/takeup.lua 9,23,19,33
  game --file lua/takeup.lua -9,-9,1,1
  paste out/mall_w.fkp @0,0 ghosts
  when made splitter >= 4 and made underground-belt >= 4
  {dc('hands')}
  {dc('maker')}
  {dc('circuit')}
  game --file lua/takeup.lua -7,-46,-3,-44
  when ghosts <= 1
  save mall
]
end +22m
""")
