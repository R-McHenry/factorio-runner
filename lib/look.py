CH = {'transport-belt':'^>v<','fast-transport-belt':'^>v<','underground-belt':'nenn','inserter':'i','fast-inserter':'f','long-handed-inserter':'l','bulk-inserter':'b','assembling-machine-2':'A','steel-furnace':'F','stone-furnace':'F','iron-chest':'c','steel-chest':'c','roboport':'R','train-stop':'T','big-electric-pole':'P','medium-electric-pole':'p','splitter':'S','fast-splitter':'S'}
def draw(L, x0, y0, x1, y1):
    from bp import dims
    g = {}
    for e in L.ents:
        n = e['name']
        if 'rail' in n: 
            g.setdefault((int(e['position']['x'])-0, int(e['position']['y'])), '+'); continue
        w, h = dims(e); d = e.get('direction', 0)
        c = CH.get(n, n[0]); 
        if n.endswith('underground-belt'): c = ')' if e['type'] == 'input' else '('
        elif len(c) == 4: c = c[d//4]
        for i in range(w):
            for j in range(h): g[int(e['position']['x']-w/2)+i if e['position']['x']-w/2 >= 0 else int(e['position']['x']-w/2-.01)+i, int(e['position']['y']-h/2)+j if e['position']['y']-h/2 >= 0 else int(e['position']['y']-h/2-.01)+j] = c
    return '\n'.join('%5d ' % y + ''.join(g.get((x, y), '.') for x in range(x0, x1)) for y in range(y0, y1))
