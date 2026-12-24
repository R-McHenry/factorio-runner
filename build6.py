# ==== p10: a second coal row, the north copper with an electric smelter that gives to the robots, more light frames
W.flush()
g = 'coal2'
W.belt(g, [(52, 47), (33, 47), (33, 53)])
for x in (42, 45, 48, 51): W.add(g, 'electric-mining-drill', x, 45, 'S')
for x in (38, 41, 44, 47): W.add(g, 'electric-mining-drill', x, 49, 'N')
W.autopole(g)
g = 'port7'; W.add(g, 'roboport', 38, -96)
g = 'cu_smelt'; CX = 27
for k in range(7):
    y = -105 + 3 * k
    for s_, a, b in ((-1, 'E', 'E'), (1, 'W', 'W')):
        hand(g, CX + s_, y, a); W.add(g, 'electric-furnace', CX + 3 * s_, y); hand(g, CX + 5 * s_, y, b, **limit('copper-plate', 4000)); W.add(g, 'passive-provider-chest', CX + 6 * s_, y)
W.belt(g, [(CX, -150), (CX, -86)])
W.autopole(g); W.autopole('port7')
g = 'cu_north'
W.belt(g, [(CX, -218), (CX, -151)]); W.belt(g, [(20, -218), (20, -203), (CX - 1, -203)])
for bx in (20, CX):
    for y in (-216, -213, -209, -206):
        for dx, d in ((-2, 'E'), (2, 'W')): W.add(g, 'electric-mining-drill', bx + dx, y, d)
W.autopole(g); W.connect(g)
# four makers of light frames by the new plates
R7 = (50, -96); g = 'ldsworks'
frame(g, R7, copper_plate=200, steel_plate=40, plastic_bar=60)
for d in 'NESW': site(g, *R7, d, 'low-density-structure', 1500, mach=A2, inn='fast-inserter', out='passive-provider-chest')
W.autopole(g)
job('job_efurn2', R4, 'E', 'electric-furnace', 16, mach=A2); job('job_bay', R4, 'E', 'cargo-bay', 1, mach=A2); job('job_ask', R4, 'W', 'requester-chest', 12); job('job_chestb', R4, 'E', 'steel-chest', 20)
job('job_floor2', R1, 'N', 'space-platform-foundation', 450, mach=A2, inn='fast-inserter'); job('job_portb', R4, 'S', 'roboport', 3)
job('job_give', R4, 'E', 'passive-provider-chest', 30)
for n in ('cu_north', 'cu_smelt', 'coal2'): print(n, __import__('collections').Counter(W.ents[k]['name'] for k in W.groups[n]))
# engines, blue packs and labs from asking chests
R8, R9, LR2 = (51, -113), (38, -113), (62, -80)
g = 'engworks'; frame(g, R8, steel_plate=40, iron_gear_wheel=40, pipe=80)
for d in 'NESW': site(g, *R8, d, 'engine-unit', 150, mach=A2, out='passive-provider-chest')
g = 'blueworks'; frame(g, R9, sulfur=20, advanced_circuit=60, engine_unit=40)
for d in 'NESW': site(g, *R9, d, 'chemical-science-pack', 200, mach=A2, out='passive-provider-chest')
W.autopole('engworks'); W.autopole('blueworks')
g = 'labs4'; frame(g, LR2, automation_science_pack=30, logistic_science_pack=30, chemical_science_pack=30, space_science_pack=30)
for d in 'NESW':
    dx, dy = D[d]
    for k in range(3): hand(g, LR2[0] + dx * (1 + 4 * k), LR2[1] + dy * (1 + 4 * k), OPP[d]); W.add(g, 'lab', LR2[0] + dx * (3 + 4 * k), LR2[1] + dy * (3 + 4 * k))
W.autopole(g)
job('job_labs', R2, 'W', 'lab', 14)
job('job_solarb', R4, 'W', 'solar-panel', 40, mach=A2)
