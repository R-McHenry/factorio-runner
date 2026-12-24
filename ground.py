"""Reads the ground of any surface of a planner: python challenge/ground.py FOLDER SURFACE X0,Y0,X1,Y1 OUT"""
import sys; sys.path.insert(0, '.')
from fk.planner import game as G
from fk.terrain.read import read_terrain
from fk.terrain.file import save
g = G.attach(sys.argv[1])
t = read_terrain(g, tuple(map(int, sys.argv[3].split(','))), sys.argv[2]); save(t, sys.argv[4])
print(t.surface, t.box, 'blocked', len(t.blocking()), {k: len(v) for k, v in t.resources.items()})
