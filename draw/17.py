from fit import Site
S = Site('s17'); S.trees = set()
from grow import rect
for f in ('guns2 guns3 guns4 guns5 guns6 guns7 guns8 guns9 ring0 ring1 ring2').split():
    try:
        for l in open(f+'.txt'):
            x, y = map(int, l.split(',')); S.taken |= rect(x-2, y-2, x+1, y+1)
    except FileNotFoundError: pass
S.taken |= rect(-71, -14, -57, 10)      # the coal plant
S.taken |= rect(50, 3, 66, 19)          # the workshop
print('# --- day 18: the near ore is gone; plates of the far east\'s rows go into the old rows\' strands')
print('import Chest from "machines.fk"')
x, y = S.fit((0, 0, 0, 0), (86, 30), 1, net=True); print(f"tie1 = Chest<entity=steel-chest> @({x}, {y})\nmore feplate13: -> tie1.fill rate=2.4/s\nmore feplate4: tie1.take rate=2.4/s ->")
x, y = S.fit((0, 0, 0, 0), (70, -30), 1, net=True); print(f"tie2 = Chest<entity=steel-chest> @({x}, {y})\nmore feplate11: -> tie2.fill rate=2.4/s\nmore feplate7: tie2.take rate=2.4/s ->")
print("less feplate4: ironbox.fill\ngone ironbox")
