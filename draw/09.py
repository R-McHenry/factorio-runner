from fit import Site
S = Site('s09')
print("# --- day 10: the silo among the pipes, and a pad by the labs")
print('import Silo, Pad from "lib.fk"')
x, y = S.fit((-4, -4, 4, 4), (36, -66), 2, net=True); print(f"silo = Silo @({x}, {y})")
S.trees = set()      # the robots fell them
x, y = S.fit((-4, -4, 3, 3), (4, -76), 1); print(f"pad = Pad<item=space-science-pack> @({x}, {y})")
print("""
more rocketstuff: -> silo.feed
more rfuel: -> silo.feed
more pu: -> silo.feed
more white: pad.take -> labs2[0].i7
more white2: labs2[-1].o7 -> labs[0].i7
""")
