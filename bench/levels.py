"""BENCH: what more explosives research is worth. python levels.py AT LIMIT LEVEL..."""
import sys; from works import *
import queue
st = S.ship().string(); free = queue.Queue(); [free.put(b) for b in ("rig", "rig2", "rig3", "rig4")]
def one(L):
    b = free.get(); o = fly(b, st, float(sys.argv[1]), int(sys.argv[2]), 40, 6, know=dict(KNOW, **{"stronger-explosives-7": L})); m = lua(b, 'rcon.print(game.forces.player.get_ammo_damage_modifier("rocket"))', "b"); free.put(b); return f"#### level {L} bonus {m}\n" + o
with TP(4) as ex:
    for o in ex.map(one, [int(a) for a in sys.argv[3:]]): print(o, flush=True)
