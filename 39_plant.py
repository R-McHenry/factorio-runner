"""Second game, step 39 (72h): with 5,900 gas in the new pipe field the plant still gave three turns in four to burning off heavy and light oil. Relief now runs only while the gas box is not full, and plastic may have every turn left over."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s19 = importlib.import_module("19_third"); from brain import *
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); relay(g, s19.s9.whole()); g.run(600); print(g.tell())
