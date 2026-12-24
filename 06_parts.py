"""Step 6: the control block's combinators, the last thing made on hand-set recipes."""
import sys; sys.path.insert(0, 'challenge/lib')
from base import *
g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); h = Hand(g)
h.research("automation-2")
h.craft("constant-combinator", 4)
for n in (15, 15, 15, 12): h.craft("decider-combinator", n)
h.craft("arithmetic-combinator", 5); g.save("s06"); print(g.clock(), h.stock())
