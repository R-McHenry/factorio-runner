"""The toolkit's own command line with a gentler play: checkpoints five game minutes apart in place of one, a look at the
conditions every 30 game seconds in place of 10 (`look`), the capital read every ten minutes (`capital`). Each look, read
and save stops the game for a part of a second. The toolkit's files are untouched."""
import sys, functools
sys.path.insert(0, "/home/runner/factorio-toolkit")
import fk.api as api
import fk.planner.play as play
play.CHECKPOINT_TICKS = 5 * 3600
_was = play.play
@functools.wraps(_was)
def gentle(*a, **k):
    k["look"], k["capital"] = 1800, 36000
    return _was(*a, **k)
play.play = gentle
for m in list(sys.modules.values()):
    if getattr(m, "__name__", "").startswith("fk") and getattr(m, "play", None) is _was: m.play = gentle
from fk.cli import main
sys.exit(main(sys.argv[1:]))
