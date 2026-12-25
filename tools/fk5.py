"""The toolkit's own command line with a gentler play: checkpoints five game minutes apart in place of one, a look at the
conditions every 30 game seconds in place of 10 (`look`), the capital read every ten minutes (`capital`). Each look, read
and save stops the game for a part of a second. The toolkit's files are untouched."""
import sys, functools
sys.path.insert(0, "/home/runner/factorio-toolkit")
import fk.api as api
import fk.planner.play as play
play.CHECKPOINT_TICKS = 5 * 3600
# what stands of the pasted pieces: one reading serves a game minute, or until something new is asked for (it cost 0.55 s,
# two a look, 17 of 28 seconds of a profiled stretch; the game itself ran 6)
import fk.planner.glance as glance
_pieces, _had = glance.pieces, {}
def pieces(game, wanted):
    t, k = game.tick(), getattr(game, "surface", None)
    h = _had.get(k)
    if h and 0 <= t - h[0] < 3600 and wanted <= h[1]: return h[2]
    got = _pieces(game, wanted)
    _had[k] = (t, set(wanted), got)
    return got
glance.pieces = pieces
_was = play.play
@functools.wraps(_was)
def gentle(*a, **k):
    k["look"], k["capital"] = 1800, 36000
    return _was(*a, **k)
play.play = gentle
for m in list(sys.modules.values()):
    if getattr(m, "__name__", "").startswith("fk") and getattr(m, "play", None) is _was: m.play = gentle
from fk.cli import main
import os
if os.environ.get("FKPROF"):
    import cProfile, pstats, signal
    pr = cProfile.Profile()
    def out(*_):
        pr.disable()
        with open("/tmp/prof.txt", "w") as f: pstats.Stats(pr, stream=f).sort_stats("cumulative").print_stats(60)
    signal.signal(signal.SIGALRM, out); signal.alarm(28); pr.enable()
sys.exit(main(sys.argv[1:]))
