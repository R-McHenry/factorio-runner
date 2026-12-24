"""Read the real game's Fulgora (a save that has seen it, loaded in .game/bench) and write it in the design's own cells: the paste is at DX, DY."""
import sys, os, dataclasses
sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from fk.api import *
from fk.planner.game import attach
DX, DY = -204, -110
if __name__ == "__main__":
    g = attach(folder=".game/bench")
    t = terrain_from_game(g, f"{-40+DX},{50+DY},{70+DX},{125+DY}", surface="fulgora")
    s = lambda cs: frozenset((x - DX, y - DY) for x, y in cs)
    f = lambda d: {k: s(v) for k, v in (d or {}).items()}
    write_terrain(dataclasses.replace(t, box=(-40, 50, 70, 125), blocked=f(t.blocked), resources={k: {(x - DX, y - DY): n for (x, y), n in v.items()} for k, v in t.resources.items()}, cliffs=s(t.cliffs), trees=s(t.trees), rocks=f(t.rocks), nests=f(t.nests), ungenerated=s(t.ungenerated)), os.path.dirname(os.path.abspath(__file__)) + "/fulgora_ground.txt")
