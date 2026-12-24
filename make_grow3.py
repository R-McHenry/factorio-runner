import make_boot; make_boot.build()
from make_boot import box
dc = lambda n: "decon %d,%d,%d,%d" % box[n]
open("grow3.plan", "w").write(f"""# Growth, part three: copper into the network, the mall's west half, and the pits taken up.
from metal
on crawl repeat 5s when ghosts >= 0 do game --file lua/crawl.lua
on bar repeat 20s when ghosts >= 0 do game --file lua/bar.lua -7_-46=4 -3_-46=4 -4_-44=4 1_-44=20 -72_-31=10 -8_-9=10
on keep repeat 20s when alert no-research do research logistics steel-processing fast-inserter logistic-science-pack
[ game --file lua/trees.lua 280,0,330,80 most=60
  decon -4,-46,-3,-46
  paste out/tap_cu.fkp @0,0 ghosts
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
  paste out/a_red.fkp @0,0 ghosts
  game --file lua/research.lua steel-processing fast-inserter logistic-science-pack
  decon -2,-5,-2,-5
  when ghosts <= 0
  save mall
]
end +40m
""")
