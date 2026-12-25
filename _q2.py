from s22_walls import *
r=Run(log=False); S = Sheet2(); a = S.put(MP, 333.5, 27.5); b = S.tile(MP, 329, 35); c = S.put(MP, 331.5, 43.5); S.wire(a, b); S.wire(b, c); r.lay(S, "the pole between")
