"""stop.py FOLDER...: stop the games of these folders (only this run's own)"""
import sys, os
from cells import ROOT
from fk.planner import game as pg
for f in sys.argv[1:]:
    d = os.path.join(ROOT, ".game", f)
    if pg.running(d):
        pg.attach(d).stop(); print("stopped", f)
