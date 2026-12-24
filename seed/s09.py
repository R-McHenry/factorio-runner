from hall import *; from g import *; import sys
g = main()
part = sys.argv[1]
if part == 'coal':
    L = Layout(); L.belt(42, 57, W, 42+36+1); L.belt(-37, 57, N, 57+9)      # to y=-8
    del_ = [(-37, 3), (-37, 15)]
    for x in (38, 35): L.at('electric-mining-drill', x, 54, 3, 3, S)
    lay(g, L)
if part == 'iron':
    L = line(0, n=12); L.belt(-47, -2, E, 9); drills(L, -2, -39, -47); lay(g, L)
