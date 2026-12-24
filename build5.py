# ==== p09: the west iron, the last of the home copper
W.flush()
for b in ((-13, 66, -11, 86), (-9, 66, -7, 86), (-30, 66, -28, 86), (-26, 66, -24, 86), (-57, 29, -37, 31), (-57, 33, -37, 35)): W.rm(*b)
g = 'fe_west'
W.belt(g, [(-153, 72), (-153, 89), (-60, 89), (-60, 104), (-53, 104)])
W.belt(g, [(-146, 72), (-146, 88)]);
W.add(g, 'splitter', -52, 104, 'E')
W.add(g, 'transport-belt', -51, 103, 'E'); W.add(g, 'transport-belt', -50, 103, 'N')
W.belt(g, [(-51, 104), (-10, 104), (-10, 88)])
for bx in (-153, -146):
    for y in (73, 76, 80, 83, 87):
        for dx, d in ((-2, 'E'), (2, 'W')):
            if sum(W.ore.get((bx + dx + a, y + b)) == 'iron-ore' for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1, 2)) >= 8:
                try: W.add(g, 'electric-mining-drill', bx + dx, y, d)
                except Clash as e: print('left out', e)
W.autopole(g); W.connect(g)
g = 'cu_top'
W.belt(g, [(-58, 27), (-36, 27), (-36, 31)])
for x in (-57, -54, -51, -48, -45): W.add(g, 'electric-mining-drill', x, 25, 'S')
W.autopole(g); W.connect(g)
print('west drills', sum('drill' in W.ents[k]['name'] for k in W.groups['fe_west']), 'belts', sum(W.ents[k]['name'] == 'transport-belt' for k in W.groups['fe_west']), 'poles', sum('pole' in W.ents[k]['name'] for k in W.groups['fe_west']))
job('job_turret', R4, 'W', 'gun-turret', 12, mach=A2); job('job_mag', R4, 'W', 'firearm-magazine', 600, mach=A2); job('job_thr', R4, 'S', 'thruster', 3, mach=A2)
exec(open(os.path.join(HERE, "ship.py")).read())
