# ==== p05: advanced oil, lubricant, acid, solid and rocket fuel; the lattices of the north
for c in [c for c, v in W.reserve.items() if v == 'chem']: W.reserve.pop(c)
g = 'adv'
P(g, (-6, -34), 'W', (0, -18), 'E', kind='pipe', avoid=[(x, y) for x in range(-5, 40) for y in range(-36, -19)])
pipes(g, 1, -18, 11, -18)
for x in RX: dive(g, x - 1, -21, -19); dive(g, x - 2, -27, -29); dive(g, x, -27, -31)
pipes(g, -1, -30, 34, -30); pipes(g, 2, -32, 41, -32); pipes(g, 35, -34, 39, -34); pipes(g, 35, -28, 39, -28)
def tank(g, x, y, item): return W.add(g, 'storage-tank', x, y)
TH = tank(g, -3, -31, 'heavy-oil'); TL = W.add(g, 'storage-tank', 43, -33, 'E')
def when(sig, n, op='>'): return dict(circuit_enabled=True, circuit_condition={"comparator": op, "constant": n, "first_signal": {"name": sig, "type": "fluid"}})
def plant3(g, x, recipe, ins, out=None, **a):
    plant2(g, x, recipe, ins, out, **a); return W.occ[(x, -38)]
c1 = plant3(g, 2, 'heavy-oil-cracking', [(1, 'water'), (-1, 'heavy')], 'light', **when('heavy-oil', 8000))
W.wire(TH, c1, 'red')
c2 = plant3(g, 32, 'light-oil-cracking', [(1, 'water'), (-1, 'light')], 'gas', **when('light-oil', 10000))
c3 = plant3(g, 37, 'light-oil-cracking', [(1, 'water'), (-1, 'light')], 'gas', **when('light-oil', 10000))
W.wire(TL, c3, 'red'); W.wire(c3, c2, 'red')
plant2(g, 7, 'lubricant', [(-1, 'heavy')])
W.autopole(g)
g = 'fuel'
plant2(g, 12, 'solid-fuel-from-light-oil', [(-1, 'light')])
hand(g, 12, -40, 'S'); W.add(g, 'assembling-machine-2', 12, -42, 'E', recipe='rocket-fuel')
dive(g, 14, -41, -33); W.add(g, 'pipe', 14, -42)
hand(g, 12, -44, 'S', **limit('rocket-fuel', 200)); W.add(g, 'passive-provider-chest', 12, -45)
W.autopole(g)
g = 'acid'
plant2(g, 21, 'sulfuric-acid', [(1, 'water')]); hand(g, 19, -38, 'W')
hand(g, 21, -40, 'N'); W.add(g, 'steel-chest', 21, -41)
W.autopole(g)
def hub_room(R):
    """keeps the cells of a lattice's machines, hands and chests free of poles"""
    for dx, dy in D.values():
        for k in range(0, 7):
            W.reserve[(R[0] + dx * k, R[1] + dy * k)] = 'hub'
            if 2 <= k <= 4:
                for s_ in (-1, 1): W.reserve[(R[0] + dx * k + s_ * abs(dy), R[1] + dy * k + s_ * abs(dx))] = 'hub'
hub_room((20, -53)); hub_room((38, -53))
W.add('port6', 'roboport', 29, -62); W.autopole('port6')
H5, H6 = (20, -53), (38, -53)
A2 = 'assembling-machine-2'
def fsite(g, R, d, recipe, stock, md='N', **k):
    """a site whose machine is turned to md, so that its pipe side is free"""
    rx, ry = R; dx, dy = D[d]; f = OPP[d]; mach = k.get('mach', A2)
    hand(g, rx + dx, ry + dy, f, k.get('inn', 'inserter'), **ing(recipe)); W.add(g, mach, rx + 3 * dx, ry + 3 * dy, md, recipe=recipe)
    hand(g, rx + 5 * dx, ry + 5 * dy, f, **limit(k.get('product') or recipe, stock))
    if W.at(rx + 6 * dx, ry + 6 * dy) is None: W.add(g, k.get('out', 'passive-provider-chest'), rx + 6 * dx, ry + 6 * dy)
g = 'parts'
frame(g, H5, electronic_circuit=120, advanced_circuit=40, copper_plate=160, steel_plate=40, plastic_bar=60)
fsite(g, H5, 'N', 'processing-unit', 400, 'E', inn='fast-inserter'); fsite(g, H5, 'S', 'processing-unit', 400, 'E', inn='fast-inserter')
fsite(g, H5, 'W', 'low-density-structure', 400, inn='fast-inserter'); fsite(g, H5, 'E', 'low-density-structure', 400, inn='fast-inserter')
g = 'robots'
frame(g, H6, engine_unit=20, electronic_circuit=60, iron_plate=30, copper_plate=30, battery=20, steel_plate=20, electric_engine_unit=20, flying_robot_frame=20, advanced_circuit=20)
fsite(g, H6, 'N', 'electric-engine-unit', 250, 'E'); fsite(g, H6, 'S', 'battery', 60, 'E', mach='chemical-plant')
fsite(g, H6, 'W', 'flying-robot-frame', 20); fsite(g, H6, 'E', 'logistic-robot', 20)
hand(g, 45, -53, 'W', 'inserter') if 0 else None
g = 'fluids2'
W.add(g, 'pipe', 22, -40); P(g, (22, -41), 'N', (22, -50), 'N', kind='pipe')
P(g, (23, -46), 'E', (22, -56), 'W', kind='pipe', avoid=[(27, y) for y in range(-60, -47)])
P(g, (24, -46), 'E', (40, -49), 'W', kind='pipe') if 0 else None
W.autopole('parts'); W.autopole('robots')
P('fluids2', (8, -40), 'N', (40, -56), 'W', kind='pipe', avoid=[(x, y) for x in range(10, 16) for y in range(-47, -40)])
P('fluids2', (25, -45), 'E', (40, -49), 'W', kind='pipe')
# concrete: a chest that robots fill by order, water from the end of the bus
g = 'concrete'
P(g, (40, -34), 'E', (46, -37), 'E', kind='pipe', avoid=[(41, y) for y in range(-35, -30)])
W.add(g, A2, 48, -37, 'W', recipe='concrete'); hand(g, 48, -39, 'N', 'fast-inserter'); W.add(g, 'steel-chest', 48, -40)
hand(g, 48, -35, 'N', **limit('concrete', 1200)); W.add(g, 'passive-provider-chest', 48, -34); W.autopole(g)
# a second iron field in the west of the patch, all of it to steel: 24 furnaces of plates, 24 of steel
g = 'st2_mine'
W.belt('st2_b', [(-27, 70), (-27, 102), (-50, 102), (-50, 100), (-49, 100)])
for y in (72, 75, 78, 81, 84):
    for dx, d in ((-2, 'E'), (2, 'W')): W.add(g, 'electric-mining-drill', -27 + dx, y, d)
smelter('st2_a', -48, 100, [0, 1, 2], 'iron-plate'); W.rm(-48, 73, -48, 73); smelt_out('st2_b', -48, 100, 3, 72)
W.belt('st2_b', [(-48, 71), (-49, 71), (-49, 69)], 'E')
smelter('st2_c', -48, 69, [0, 1, 2], 'steel-plate'); W.rm(-48, 42, -48, 42); smelt_out('st2_d', -48, 69, 3, 41)
W.belt('st2_d', [(-48, 40), (-48, 38)])
for y in (40, 39): hand('st2_d', -47, y, 'W', 'fast-inserter', **limit('steel-plate', 3000)); W.add('st2_d', 'passive-provider-chest', -46, y)
W.rm(-18, 60, -18, 60); W.add('st2_k', 'splitter', -18, 60, 'W')
P('st2_k', (-19, 61), 'W', (-40, 69), 'W')
W.add('st2_k', 'splitter', -41, 69, 'W'); W.belt('st2_k', [(-42, 69), (-47, 69)])
P('st2_k', (-42, 70), 'W', (-47, 100), 'W', avoid=[(x, y) for x in range(-55, -42) for y in range(60, 99)])
for x in (43, 46):
    for y, d in ((52, 'S'), (56, 'N')):
        if (x, y) != (46, 56): W.add('co4', 'electric-mining-drill', x, y, d)
for q_ in ('st2_mine', 'st2_a', 'st2_c', 'st2_d', 'co4'): W.autopole(q_)

job('job_engW', R4, 'W', 'engine-unit', 100, mach=A2); job('job_engE', R4, 'E', 'engine-unit', 100, mach=A2); job('job_asm2b', R4, 'S', 'assembling-machine-2', 16); job('job_pass', R4, 'W', 'passive-provider-chest', 14); job('job_port', R4, 'S', 'roboport', 4)
job('job_engine', R1, 'N', 'engine-unit', 100); job('job_blueW', B1, 'W', 'chemical-science-pack', 60, mach=A2)
job('job_silo', R4, 'S', 'rocket-silo', 1, mach=A2, inn='fast-inserter'); job('job_ship', R4, 'E', 'space-platform-starter-pack', 1, mach=A2)
# the reactor's cells by order, so that its asking chest is free
W.flush(); W.rm(-16, -14, -16, -14); W.add('cells', 'steel-chest', -16, -14)
hand('oretap', -9, 62, 'W', **limit('iron-ore', 200)); W.add('oretap', 'passive-provider-chest', -8, 62); W.autopole('oretap')
labarm('labs3', 0, -1, [2]); labarm('labs3', 0, 1, []); labarm('labs3', -1, 0, [3]); W.autopole('labs3')
# the gas has to go somewhere or the refineries stop: solid fuel from it, into a second rocket fuel maker
g = 'fuel2'
W.add(g, 'chemical-plant', 48, -29, 'W', recipe='solid-fuel-from-petroleum-gas'); pipes(g, 40, -28, 46, -28)
hand(g, 50, -29, 'W'); W.add(g, A2, 52, -29, 'N', recipe='rocket-fuel')
P(g, (45, -34), 'E', (52, -31), 'S', kind='pipe', avoid=[(46, -30), (46, -29)])
hand(g, 52, -27, 'N', **limit('rocket-fuel', 1000)); W.add(g, 'passive-provider-chest', 52, -26); W.autopole(g)
# the silo and its asking chest (taken from the first mall)
g = 'silo'
W.add(g, 'rocket-silo', 8, -70, recipe='rocket-part', use_transitional_requests=True); frame(g, (14, -70), processing_unit=60, low_density_structure=60, rocket_fuel=60)
hand(g, 13, -70, 'E', 'fast-inserter'); W.autopole(g)
W.add('pad', 'cargo-landing-pad', 45, -70, **reqs(space_science_pack=1000)) 
