from fk.api import read_terrain
def water(): return read_terrain('challenge/seed/ground.txt').blocking()
