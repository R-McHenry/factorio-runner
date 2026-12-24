# ==== p07: the silo's benches, the station
job('job_floor', R1, 'N', 'space-platform-foundation', 300, mach=A2, inn='fast-inserter')
job('job_coll', R4, 'E', 'asteroid-collector', 4, mach=A2); job('job_crush', R4, 'E', 'crusher', 3, mach=A2); job('job_efurn', R4, 'E', 'electric-furnace', 2, mach=A2)
job('job_solar', R4, 'W', 'solar-panel', 10, mach=A2); job('job_pack', R4, 'S', 'space-platform-starter-pack', 1, mach=A2); job('job_pad', R4, 'S', 'cargo-landing-pad', 1, mach=A2)

def space_file(name, ents, wires=()):
    """a layout for a platform, hub at -4..3: entity lines, poles joined to every pole in reach; and the floor under it"""
    keys = {}; occ = {}; L = [f'fkp 3 {name}']; body = []; poles = []
    for i, (n, x, y, d, a) in enumerate(ents):
        k = f'e{i}'; cs = [tuple(c) for c in CAT.cells(n, (x, y), IDX[d])]
        for c in cs:
            if c in occ or (-4 <= c[0] <= 3 and -4 <= c[1] <= 3): raise Clash(f'{name}: {n} {x},{y} on {occ.get(c, "hub")} at {c}')
            occ[c] = n
        if n in REACH: poles.append((k, n, *W.center(dict(cells=cs))))
        body.append(f'e {k} {n} {x},{y}' + (f' {d}' if d != 'N' else '') + ''.join(f' {b}={q(v)}' for b, v in sorted(a.items())))
    seen = set()
    for i, (k, n, x, y) in enumerate(poles):
        for k2, n2, x2, y2 in poles[:i]:
            if math.dist((x, y), (x2, y2)) <= min(REACH[n], REACH[n2]): L.append(f'w 0 copper {k2} {k}'); seen |= {k, k2}
    cov = {(cx, cy) for _, n, x, y in poles for cx in range(math.floor(x - SUP[n]), math.ceil(x + SUP[n])) for cy in range(math.floor(y - SUP[n]), math.ceil(y + SUP[n]))}
    for n, x, y, d, a in ents:
        if any(w in n for w in POWERED + ('collector',)) and not any(tuple(c) in cov for c in CAT.cells(n, (x, y), IDX[d])): print(name, 'NO POWER', n, x, y)
    print(name, len(ents), 'lone poles', [p[0] for p in poles if p[0] not in seen], 'floor', len(occ))
    open(os.path.join(HERE, 'out', name + '.fkp'), 'w').write('\n'.join(L + body) + '\n')
    rows = {}
    for x, y in occ: rows.setdefault(y, []).append(x)
    data = ','.join(f'[{y}]={{{",".join(map(str, sorted(v)))}}}' for y, v in sorted(rows.items()))
    open(os.path.join(HERE, 'lua', name + '_floor.lua'), 'w').write(
        f'-- floor ghosts under {name}: surface=NAME\nlocal s = game.surfaces[ARGS.kv.surface] local n = 0\nfor y, r in pairs({{{data}}}) do for _, x in pairs(r) do local t = s.get_tile(x, y)\n'
        'if t.name == "empty-space" and not s.find_entity("tile-ghost", {x + 0.5, y + 0.5}) then s.create_entity{name = "tile-ghost", inner_name = "space-platform-foundation", position = {x + 0.5, y + 0.5}, force = "player"} n = n + 1 end end end\nrcon.print("floor ghosts " .. n)\n')
def chunk(k): return {'chunk-filter': [{"index": 1, "name": k + '-asteroid-chunk'}]}
def station():
    F = lambda *n: filt(*n)
    return [('inserter', 4, 0, 'E', {}), (A2, 6, 0, 'N', dict(recipe='space-science-pack')),
     ('inserter', 6, -2, 'N', {}), ('crusher', 7, -4, 'N', dict(recipe='carbonic-asteroid-crushing')), ('inserter', 6, -6, 'N', {}), ('asteroid-collector', 6, -8, 'N', chunk('carbonic')), ('inserter', 8, -4, 'W', F('carbonic-asteroid-chunk')),
     ('inserter', 6, 2, 'S', {}), ('crusher', 7, 4, 'N', dict(recipe='oxide-asteroid-crushing')), ('inserter', 6, 6, 'S', {}), ('asteroid-collector', 6, 8, 'S', chunk('oxide')), ('inserter', 8, 4, 'W', F('oxide-asteroid-chunk')),
     ('inserter', 8, 0, 'E', {}), ('electric-furnace', 10, 0, 'N', {}), ('inserter', 12, 0, 'E', {}), ('crusher', 14, 0, 'N', dict(recipe='metallic-asteroid-crushing')), ('inserter', 15, 0, 'E', {}), ('asteroid-collector', 17, 0, 'E', chunk('metallic')), ('inserter', 13, -2, 'S', F('metallic-asteroid-chunk')),
     *[('solar-panel', x, y, 'N', {}) for x, y in ((0, -6), (-3, -6), (0, -9), (-3, -9), (0, 5), (-3, 5), (0, 8), (-3, 8))],
     *[('medium-electric-pole', x, y, 'N', {}) for x, y in ((4, -5), (8, -2), (4, 2), (8, 2), (4, 6), (15, -2), (-5, -8), (-5, 7), (2, -8), (2, 7))]]
space_file('station', station())
# a third column of drills on the home iron, into the main line
g = 'fe_mine3'
W.belt(g, [(-18, 86), (-18, 62), (-11, 62)])
for y in (67, 70, 73, 76, 79, 82, 85):
    for dx, d in ((-2, 'E'), (2, 'W')):
        if any(W.ore.get((-18 + dx + a, y + b)) for a in (-1, 0, 1) for b in (-1, 0, 1)):
            try: W.add(g, 'electric-mining-drill', -18 + dx, y, d)
            except Clash as e: print('left out', e)
W.autopole(g)
