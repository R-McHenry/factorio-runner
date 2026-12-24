from fit import Site
S = Site('s16'); S.trees = set()
from grow import rect
for c in ((60, 14), (60, 7)): S.taken |= rect(c[0]-4, c[1]-4, c[0]+4, c[1]+4)
for l in open('guns6.txt'): x, y = map(int, l.split(',')); S.taken |= rect(x-2, y-2, x+1, y+1)
print("# --- day 17: a plant for explosives; robots bring its coal and sulfur and fetch what it makes")
x, y = S.fit((-1, -2, 1, 1), (-12, -66), 1, net=True, r=40)
print(f"boom = ChemPlant<recipe=explosives> @({x}, {y})\nmore water9: -> boom.in1")
print("# the tenth iron row has plates to spare: to the gears of the red packs, and into a chest beside the workshop")
x, y = S.fit((0, 0, 0, 0), (54, 12), 1, net=True)
print(f"ironbox2 = Provider @({x}, {y})\nmore feplate3: -> gear1.feed, ironbox2.fill rate=1.3/s")
