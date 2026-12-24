"""fk's command line, with a play looking at the game every LOOK game ticks (2 s) and no capital reads. Same words as `python -m fk`."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import fk.planner.play as P
P.play.__kwdefaults__.update(look=int(os.environ.get("LOOK", "120")), capital=0)
import fk.planner as Q
from fk.cli import main
sys.exit(main(sys.argv[1:]))
