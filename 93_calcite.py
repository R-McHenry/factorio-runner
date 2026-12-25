"""Step 93 (310h): the calcite under both small drills gone, no steam, no iron: blackout. The site moves 13 tiles south to the field's middle (29,000 under each drill), then the first load goes home. 93_calcite.py GAME"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
W = importlib.import_module("86_swap"); N = W.N; from vulcan import *; V, SP, L, S9, P7 = W.V, W.SP, W.L, W.S9, W.P7
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; OLD = 70
    print(N.aboard(g, steel_chest=1)); L.walk(g, N.X+9, OLD); P7.ask(g); W.up(g, N.X-1, OLD-4, N.X+10, OLD+6); W.put(g, W.calcitesite(), N.X+10, N.Y-5)
    N.fetch(g, 250, 1500); L.walk(g, *S9.HOME); P7.ask(g, trash="yes"); g.run(60); print(g.clock(), S9.net(g, "calcite"))
