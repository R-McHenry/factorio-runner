#!/bin/bash
# The chain of the real run, link by link: which plan was played from which save, and what it left. Run from the toolkit's root.
# Not run in one go so far. Where a link went on from an hourly save the comment says so; there the plan is the later, mended one.
set -e
D=.game/main; S=$D/planner/write/saves
draw() { env "$@" python challenge/make.py > /dev/null; env "$@" python challenge/plans.py; }      # layouts and plans; B13, B15, B16, B18 name the save a stage starts from
play() { python -m fk sim play challenge/$1.plan --fresh --folder $D; }
export H8=11 H9=9 H10=30
bash challenge/start.sh $D
draw; for n in 1 2 3 4 5 6 7 8 9; do play s$n; done                   # s1..s9: ring, farms, blue science, rocket silo
draw; play s10                                                        # the first platform, space packs, logistic-system: saves s10, s11 (s10b and s10c went on from q3 and r3)
draw B13=s11; play s13                                                # requester chests (s12), the thruster's research (s13), goods for the ship (s14; really in three pieces: from s12, s13, and three hours later s13c), the bank, the founding
# When the hub stands (lua/surf.lua shows platform-1), save by hand as s15a:  python -m fk game --file (game.server_save("s15a"))
draw B15=s15a; play s15                                               # built, stocked, off to Nauvis. An hour in (s15k), before it leaves, is where s16 goes on
draw; play s16                                                        # from s15k: Nauvis, the harbour, Vulcanus' discovery (s16), Vulcanus (s17)
draw B18=s16; play s18                                                # Vulcanus and back, 740 packs, Gleba, Fulgora's discovery (s18), Fulgora
draw B18=s16 B19=s18w; play s19                                        # from an hourly save an hour after s18 (s18w), before the ship leaves for Fulgora: the tower at the reactor, Fulgora and back
draw; play s21                                                        # from s20, the ship staying at Nauvis: production science (s22, s23)
draw; play s24                                                        # from s23: batteries, robot frames, utility science
draw; play s28                                                        # from an hourly save after s27 (s27x, 67h40m): packs, Fulgora, Gleba, Nauvis
draw; play s30                                                        # from s29: fifty more robots
draw; play s31                                                        # from s30: 300 production packs, robot capacity 2
