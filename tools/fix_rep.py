s = open('replicator.py').read()
s = s.replace('''def drop(c, key, x, y, ore, out, limit):''', '''def drop(c, key, x, y, ore, out, limit, poles=True):''')
s = s.replace('''    c.add(key + "pole", M, x + 6, y + 2)
    for k, dx''', '''    if poles:           # one row of them serves two units
        c.add(key + "polew", M, x + 4, y + 2), c.add(key + "polee", M, x + 8, y + 2)
    for k, dx''')
s = s.replace('drop(c, f"g{i}", 2, -22 + 3 * i, o, out, 600)', 'drop(c, f"g{i}", 2, -22 + 3 * i, o, out, 600, i % 2 == 0)')
s = s.replace('''    c.add(key + "pole", M, x + 5, y + 2)
''', '''    for i, (a, b) in enumerate(((1, 1), (5, 2), (9, 2))):
        c.add(key + f"pole{i}", M, x + a, y + b)
''')
open('replicator.py', 'w').write(s)
