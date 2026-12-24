"""Step 12: the plant's out chest gives actively (2,300 solid fuel filled the passive one and stopped everything from 34h06 to 38h); the plant's relief recipes go first (plastic, wanted but without gas, held the plant while light oil stopped the refinery); three speed modules in the plant."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s11 = importlib.import_module("11_modules"); from brain import *
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); relay(g, s11.s9.whole(), r10={"speed-module": 3}); built(g, 600)
    print("modules", bring(g, {"speed-module": 3}, 7200), g.clock()); targets(g, 10, speed_module=0); s11.modules(g, "chemical-plant", .5, -.5, {"speed-module": [0, 1, 2]}, 4); g.run(60); g.save("s12")
