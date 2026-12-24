# ==== p32: steel off the eastern iron by asking chests; the eastern copper (3.1M at 521..557,-164..-122): seven ports in a chain, one belt, 24 electric furnaces that give to the robots
W.flush()
g4 = __import__('fk.terrain', fromlist=['load']).load(os.path.join(HERE, 'ground4.txt')); W.block |= {tuple(c) for c in g4.blocking()} | {tuple(c) for c in g4.cliffs}
g = 'steel3'
for k in range(8):
    x = 126 + 4 * k
    W.add(g, 'requester-chest', x, -56, **reqs(iron_plate=200)); hand(g, x, -55, 'N'); W.add(g, 'electric-furnace', x, -53); hand(g, x, -51, 'N', **limit('steel-plate', 3000)); W.add(g, 'passive-provider-chest', x, -50)
W.autopole(g); W.connect(g)
CY, BX = -143, 315; g = 'cu4p'; BY = -72
for x, y in ((302, -86), (330, -132), (379, -156), (428, -156), (477, -156), (526, -156)): W.add(g, 'roboport', x, y)
for x, y in ((270, -66), (292, -84), (310, -104), (322, -131), (348, -146), (377, -146), (406, -146), (435, -146), (464, -146), (493, -146), (518, -153)): W.add(g, 'big-electric-pole', x, y)
W.autopole(g); W.connect(g)
g = 'cu4'
W.belt(g, [(557, CY), (512, CY), (512, -150), (BX, -150), (BX, BY), (92, BY)])
for k in range(12):
    x = 523 + 3 * k
    W.add(g, 'electric-mining-drill', x, CY - 2, 'S'); W.add(g, 'electric-mining-drill', x, CY + 2, 'N')
    x = 93 + 3 * k
    for s_, a in ((-1, 'S'), (1, 'N')):
        hand(g, x, BY + s_, a); W.add(g, 'electric-furnace', x, BY + 3 * s_); hand(g, x, BY + 5 * s_, a, **limit('copper-plate', 12000)); W.add(g, 'passive-provider-chest', x, BY + 6 * s_)
W.autopole(g); W.connect(g); W.flush()
for n_ in ('steel3', 'cu4p', 'cu4'):
    p = os.path.join(HERE, 'out', n_ + '.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)
print({k: __import__('collections').Counter(W.ents[e]['name'] for e in W.groups[k]) for k in ('steel3', 'cu4p', 'cu4')})
job('job_belt', R4, 'S', 'transport-belt', 700, mach=A2); job('job_portf', R4, 'S', 'roboport', 7); job('job_efurn4', R4, 'E', 'electric-furnace', 32, mach=A2); job('job_bigpolec', R4, 'W', 'big-electric-pole', 16); job('job_drill', R4, 'E', 'electric-mining-drill', 26, mach=A2)
W.flush()
g = 'cufeed'      # copper from the robots onto the copper main, for the south circuit lines, whose own field is dug out
for x in (-14, -10, -6, -2): W.add(g, 'requester-chest', x, 24, **reqs(copper_plate=200)); hand(g, x, 25, 'N', 'fast-inserter')
W.autopole(g); W.connect(g); W.flush()
p = os.path.join(HERE, 'out', g + '.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)
g = 'sfuel'      # the coal under the west drills is dug out: solid fuel onto the coal belt that fires the stone furnaces
for x in (24, 27): W.add(g, 'requester-chest', x, 56, **reqs(solid_fuel=100)); hand(g, x, 55, 'S')
W.autopole(g); W.connect(g); W.flush()
p = os.path.join(HERE, 'out', g + '.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)
