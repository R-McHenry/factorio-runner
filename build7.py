# ==== p11: circuits straight off the north furnaces' chests; wider iron outlet
W.flush()
g = 'greens'
for y in (-102, -99, -90): W.rm(20, y, 20, y); W.add(g, 'medium-electric-pole', 20, y + 1)      # these three poles move one cell on
for k in range(7):
    y = -105 + 3 * k
    hand(g, 20, y, 'E', 'fast-inserter'); W.add(g, 'assembling-machine-1', 18, y, recipe='copper-cable'); hand(g, 16, y, 'E', 'fast-inserter')
    W.add(g, 'assembling-machine-1', 14, y, recipe='electronic-circuit'); W.add(g, 'requester-chest', 11, y, **reqs(iron_plate=60)); hand(g, 12, y, 'W')
    hand(g, 12, y + 1, 'E', **limit('electronic-circuit', 3000)); W.add(g, 'passive-provider-chest', 11, y + 1)
W.autopole(g)
g = 'ironout'
for x in (2, 4, 6, 8): hand(g, x, 37, 'N', 'fast-inserter', **limit('iron-plate', 3000)); W.add(g, 'passive-provider-chest', x, 38)
W.autopole(g)
