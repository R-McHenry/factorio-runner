"""A play looks at its conditions every 10 game seconds; on a base of ten thousand pieces the looks take longer than the game. FK_LOOK (ticks) sets another
interval, from here and not in the toolkit. Put this folder on PYTHONPATH."""
import os
if os.environ.get("FK_LOOK"):
    try:
        import fk.planner.play as p
        n = int(os.environ["FK_LOOK"])
        p.LOOK_TICKS = n
        for f in (p.play, p.Play.__init__):
            if f.__kwdefaults__ and "look" in f.__kwdefaults__: f.__kwdefaults__["look"] = n
            if f.__defaults__:
                names = f.__code__.co_varnames[:f.__code__.co_argcount][-len(f.__defaults__):]
                f.__defaults__ = tuple(n if k == "look" else v for k, v in zip(names, f.__defaults__))
    except Exception as e: print("fast:", e)
