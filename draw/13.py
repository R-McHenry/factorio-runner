from fit import Site
S = Site('s13'); S.trees = set()
print("# --- day 14: batteries for robots, more fuel for rockets")
x, y = S.am((-10, -62), 1); print(f"batt = ChemPlant<recipe=battery> @({x}, {y})")
x, y = S.am((14, -84), 1); print(f"solid2 = ChemPlant<recipe=solid-fuel-from-light-oil> @({x}, {y})")
for i in range(3, 7):
    x, y = S.am((6 + 5 * (i - 3), -90), 1); print(f"rfu{i} = FluidMaker<recipe=rocket-fuel, entity=assembling-machine-2> @({x}, {y})")
print("""
more acid: -> batt.in1
more light: -> solid2.in1, rfu3.fin, rfu4.fin, rfu5.fin, rfu6.fin
more solid2: solid2.take -> rfu3.feed, rfu4.feed, rfu5.feed, rfu6.feed
more rfuel: rfu3.take, rfu4.take, rfu5.take, rfu6.take ->
""")
