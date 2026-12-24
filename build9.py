# ==== p13: two more ports (the circuit lines' asking chests, the east), two more plastic plants
W.flush()
g = 'port8'; W.add(g, 'roboport', 4, -96); W.autopole(g)
g = 'port9'; W.add(g, 'roboport', 64, -44); W.autopole(g)
g = 'plastic2'
for y, d in ((-36, 'S'), (-32, 'N')):
    W.add(g, 'chemical-plant', 57, y, d, recipe='plastic-bar'); hand(g, 55, y, 'W', 'fast-inserter'); hand(g, 59, y, 'W', **limit('plastic-bar', 1000)); W.add(g, 'passive-provider-chest', 60, y)
P(g, (45, -29), 'N', (56, -34), 'E', kind='pipe', avoid=[(46, y) for y in range(-31, -25)])
W.autopole(g)
