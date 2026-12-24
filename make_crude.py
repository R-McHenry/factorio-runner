"""The southern oil field: seven wells piped to two pumps on the west side of the stub at c 291 (dead end y 234)"""
from fkc import *
W = [(186, 234), (176, 236), (168, 239), (192, 238), (176, 241), (186, 240), (173, 244)]
L = ['import Pumpjack from "machines.fk"', 'import Pump, Tank from "power.fk"'] + [f"w{i} = Pumpjack @({x}, {y})" for i, (x, y) in enumerate(W)]
L += ["p1 = Pump<fluid=crude-oil> @(288, 222, rot 1)", "p2 = Pump<fluid=crude-oil> @(288, 216, rot 1)", "t1 = Tank<fluid=crude-oil> @(281, 219)", "t2 = Tank<fluid=crude-oil> @(277, 219)",
      "net crude: " + ", ".join(f"w{i}.out" for i in range(7)) + " -> t1.fill, t2.fill, p1.back, p2.back"]
if __name__ == "__main__": compile_("crude", "\n".join(L)+"\n", (160, 205, 289, 252), ground="out/groundC.txt", keep=rect(290, 200, 296, 240))
