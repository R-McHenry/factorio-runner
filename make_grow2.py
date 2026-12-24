import make_boot; make_boot.build()
from make_boot import box
dc = lambda n: "decon %d,%d,%d,%d" % box[n]
open("grow2.plan", "w").write(f"""# Growth, part two: the first smelter on iron and the first bus lane; the copper line and its smelter; then the mall's west half.
from north
on crawl repeat 5s when ghosts >= 0 do game --file lua/crawl.lua
on bar repeat 20s when ghosts >= 0 do game --file lua/bar.lua -7_-46=4 -3_-46=4 -4_-44=4 1_-44=20 -72_-31=10 -8_-9=10
on keep repeat 20s when alert no-research do research logistics logistic-science-pack steel-processing
[ {dc('kiln2')}
  {dc('drill')}
  {dc('cable')}
  {dc('gear')}
  paste out/a_gear.fkp @0,0 ghosts
  request @{make_boot.H2[0]},{make_boot.H2[1]} requester-chest iron-plate=40 iron-gear-wheel=40 electronic-circuit=30 copper-plate=10 transport-belt=4 wood=10 copper-cable=10 stone=20
  paste out/a_kiln2.fkp @0,0 ghosts
  paste out/a_hands.fkp @0,0 ghosts
  paste out/smelt_i0.fkp @0,0 ghosts
  paste out/feed_i0.fkp @0,0 ghosts
  when have transport-belt >= 330 and made inserter >= 40
  paste out/line_copper.fkp @0,0 ghosts
  when have transport-belt >= 160 and ghosts <= 60
  paste out/feed_c0.fkp @0,0 ghosts
  paste out/port4.fkp @0,0 ghosts
  when have transport-belt >= 130 and ghosts <= 60
  paste out/smelt_c0a.fkp @0,0 ghosts
  when ghosts <= 0
  at +1m
  save metal
  paste out/smelt_c0b.fkp @0,0 ghosts
]
end +40m
""")
