"""Every ring that stands, as one file: out/base.fkp. Pasted over itself it adds only what is new. `--opening`: see make_core.py."""
from make_blue import *
L.take_in(OUT + "/oil_raw.fkp", "oil")
L.pole(-30, -17, tag="line"); L.pole(-30, -23, tag="line"); L.line((-42, 0), (-30, -17), tag="line", step=8); L.line((-30, -17), (-16, -7), tag="line", step=8)
L.line((4, 3), (9, -7), tag="line", step=8); L.line((9, -7), (14, -7), tag="line")
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); L.powered(); L.check(g.blocking()); R.report(); K.report(); B.report()
    L.write("base_noask", lambda k, e: not k.startswith("blue.ask"))
    print(dict(L.write(sys.argv[1] if len(sys.argv) > 1 else "base")))
