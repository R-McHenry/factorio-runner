from fit import Site
S = Site('s15'); S.trees = set()
print("# --- day 16: more steel, without coal: ten electric furnaces on the plates the ninth iron row cannot sell")
x, y = S.fit((-28, -3, 1, 3), (100, -34), 1); print("import ESteel from \"lib.fk\"")
print(f"steel4 = Stack<cell=ESteel, n=10> @({x}, {y}, rot 2)")
print("""more feplate11: -> steel4[0].a_in
more steel9: steel4[-1].p_out ->
steel4end = Provider @(0, 0)""".replace("steel4end = Provider @(0, 0)", ""))
