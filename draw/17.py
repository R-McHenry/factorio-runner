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
print('import Tie from "lib.fk"')
x, y = S.fit((-2, 0, 0, 0), (86, 30), 1, net=True); print(f"tie1 = Tie<item=iron-plate> @({x}, {y})\nmore feplate13: -> tie1.a rate=2.5/s\nmore feplate4: tie1.z ->")
x, y = S.fit((-2, 0, 0, 0), (70, -30), 1, net=True); print(f"tie2 = Tie<item=iron-plate> @({x}, {y})\nmore feplate11: -> tie2.a rate=2.5/s\nmore feplate7: tie2.z ->")
