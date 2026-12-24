# ==== p07: the silo's benches, the station
job('job_floor', R1, 'N', 'space-platform-foundation', 300, mach=A2, inn='fast-inserter')
job('job_coll', R4, 'E', 'asteroid-collector', 4, mach=A2); job('job_crush', R4, 'E', 'crusher', 3, mach=A2); job('job_efurn', R4, 'E', 'electric-furnace', 2, mach=A2)
job('job_solar', R4, 'W', 'solar-panel', 10, mach=A2); job('job_pack', R4, 'S', 'space-platform-starter-pack', 1, mach=A2); job('job_pad', R4, 'S', 'cargo-landing-pad', 1, mach=A2)

def space_file(name, ents, extra=()):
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
    # a platform builds floor only next to floor: join islands to the hub's floor by the shortest straight walk
    # a collector's front row hangs over space, with three free rows ahead of it
    mouth = set()
    for n, x, y, d, a in ents:
        if n == 'asteroid-collector': dx, dy = dict(N=(0, -1), E=(1, 0), S=(0, 1), W=(-1, 0))[d]; mouth |= {(x + dx * i + dy * j, y + dy * i + dx * j) for i in (1, 2, 3, 4) for j in (-1, 0, 1)}
    if any(c in occ and c in mouth and (occ[c] != 'asteroid-collector') for c in occ): print(name, 'MOUTH BLOCKED')
    floor = set(occ) - mouth | set(extra) | {(a, b) for a in range(-5, 5) for b in range(-5, 5)}
    while True:
        main = {(0, 0)}; st = [(0, 0)]
        while st:
            a, b = st.pop()
            for c in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if c in floor and c not in main: main.add(c); st.append(c)
        rest = floor - main
        if not rest: break
        a, b = min(((a, b) for a in rest for b in main), key=lambda t: (abs(t[0][0] - t[1][0]) + abs(t[0][1] - t[1][1]), t))
        while a != b:
            a = (a[0] + (b[0] > a[0]) - (b[0] < a[0]), a[1]) if a[0] != b[0] else (a[0], a[1] + (b[1] > a[1]) - (b[1] < a[1]))
            floor.add(a)
    # and refuses a tile that would close a hole: fill every hole (diagonal gaps count as closed)
    X0, X1 = min(a for a, _ in floor) - 1, max(a for a, _ in floor) + 1; Y0, Y1 = min(b for _, b in floor) - 1, max(b for _, b in floor) + 1
    out = {(X0, Y0)}; st = [(X0, Y0)]
    while st:
        a, b = st.pop()
        for c in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if X0 <= c[0] <= X1 and Y0 <= c[1] <= Y1 and c not in floor and c not in out: out.add(c); st.append(c)
    floor = {(a, b) for a in range(X0, X1 + 1) for b in range(Y0, Y1 + 1)} - out
    occ = {c: 1 for c in floor if not (-5 <= c[0] <= 4 and -5 <= c[1] <= 4)}
    print(name, len(ents), 'lone poles', [p[0] for p in poles if p[0] not in seen], 'floor', len(occ))
    open(os.path.join(HERE, 'out', name + '.fkp'), 'w').write('\n'.join(L + body) + '\n')
    rows = {}
    for x, y in occ: rows.setdefault(y, []).append(x)
    data = ','.join(f'[{y}]={{{",".join(map(str, sorted(v)))}}}' for y, v in sorted(rows.items()))
    open(os.path.join(HERE, 'lua', name + '_floor.lua'), 'w').write(
        f'-- floor ghosts under {name}: surface=NAME\nlocal s = game.surfaces[ARGS.kv.surface] local n = 0\nfor y, r in pairs({{{data}}}) do for _, x in pairs(r) do local t = s.get_tile(x, y)\n'
        'if t.name == "empty-space" and not s.find_entity("tile-ghost", {x + 0.5, y + 0.5}) then s.create_entity{name = "tile-ghost", inner_name = "space-platform-foundation", position = {x + 0.5, y + 0.5}, force = "player"} n = n + 1 end end end\nrcon.print("floor ghosts " .. n)\n')
    # the whole paste as one Lua file: fk's own paste lays floor under a collector's mouth, and the game then refuses the collector
    from fk.layout import text, blueprint
    from fk.game.write import _anchor
    lay = text.loads('\n'.join(L + [b for b in body if ' asteroid-collector ' not in b]) + '\n', name); bp = blueprint.encode(blueprint.to_blueprint(lay, CAT)); (_, (ax, ay)) = _anchor(lay, CAT)
    cols = ', '.join('{%s, %s, %d, "%s"}' % (*W.center(dict(cells=[tuple(c) for c in CAT.cells(n, (x, y), IDX[d])])), IDX[d], a['chunk-filter'][0]['name']) for n, x, y, d, a in ents if n == 'asteroid-collector')
    ctr = [W.center(dict(cells=[tuple(c) for c in CAT.cells(n, (x, y), IDX[d])])) for n, x, y, d, a in ents if n not in ('asteroid-collector', 'thruster')]; mx = min(c[0] for c in ctr); my = min(c[1] for c in ctr)
    open(os.path.join(HERE, 'lua', name + '.lua'), 'w').write(
        f'-- {name} as ghosts on a platform whose floor stands: surface=NAME\nlocal s = game.surfaces[ARGS.kv.surface] local i = game.create_inventory(1) i.insert("blueprint") i[1].import_stack("{bp}")\n'
        f'local function put(x, y) return i[1].build_blueprint{{surface = s, force = "player", position = {{x, y}}, build_mode = defines.build_mode.forced, skip_fog_of_war = false}} end\n'
        f'local ax, ay, g, say = {ax}, {ay}, nil, "" for k = 1, 5 do g = put(ax, ay) local mx, my = 1e9, 1e9 for _, e in pairs(g) do if e.ghost_name ~= "asteroid-collector" and e.ghost_name ~= "thruster" then mx = math.min(mx, e.position.x) my = math.min(my, e.position.y) end end\n'
        f'local dx, dy = {mx} - mx, {my} - my say = say .. " " .. dx .. "," .. dy if #g == 0 or (dx == 0 and dy == 0) then break end for _, e in pairs(g) do if e.valid then e.destroy() end end ax = ax + dx ay = ay + dy end\n'
        f'local cs = {{{cols}}} for _, c in pairs(cs) do local e = s.create_entity{{name = "entity-ghost", inner_name = "asteroid-collector", position = {{c[1], c[2]}}, direction = c[3], force = "player"}} if e then e.set_filter(1, c[4]) say = say .. " collector" end end\n'
        f'i.destroy() rcon.print("ghosts " .. #g .. " of {len(ents)}, moves" .. say)\n')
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
