from fit import Site
S = Site('s09')
print("# --- day 10: the silo among the pipes, and a pad by the labs")
print('import Silo, Pad from "lib.fk"')
x, y = S.fit((-4, -4, 4, 4), (36, -66), 2, net=True); print(f"silo = Silo @({x}, {y})")
S.trees = set()      # the robots fell them
x, y = S.fit((-4, -4, 3, 3), (4, -76), 1); print(f"pad = Pad<item=space-science-pack, item2=metallurgic-science-pack> @({x}, {y})")
x, y = S.fit((-2, -2, 1, 1), (38, 85), 1); print(f"rp_se = Port @({x}, {y})")
x, y = S.fit((0, 0, 0, 0), (34, -52), 1, net=True); print(f"rcbox = Chest<entity=active-provider-chest> @({x}, {y})")
print("""
more rocketstuff: -> silo.feed
more rfuel: -> silo.feed
more pu: -> silo.feed
more white: pad.take -> labs2[0].i7
more metal: pad.take2 -> labs2[0].i8
more rcirc: -> rcbox.fill rate=0.1/s
""")
