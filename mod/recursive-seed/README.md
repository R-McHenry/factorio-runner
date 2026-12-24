# recursive-seed

A small mod for Factorio 2.1 (played here with Space Age on; not tried without) with two things that let a blueprint lay blueprints.

**Blueprint deployer**: a chest of one slot for a blueprint, a book or a deconstruction planner. Wired signals tell it what to do:

| signal | meaning |
|---|---|
| construction-robot > 0 | when this comes true: lay the blueprint as ghosts, once. Another page is another order |
| D | patience: "true" means the robot signal is at least D (a decider that counts up while its conditions hold); another page also waits D ticks from the last one laid |
| P | the page of a book, 1 is the first |
| X, Y, R | where, in tiles from the deployer, and quarter turns |
| C > 0 | while empty: copy the book of any deployer on the same wire. A blueprint cannot hold itself, so the wire hands it down |
| S | shy: keep still for S ticks after any other deployer on the same red wire has laid something |
| U > 0 | lay over what stands: better machines become upgrade orders |
| deconstruction-planner > 0 | order out the box W by H about X, Y; with I = 1 only the inserters in it, with I = 2 all but the poles |

**Area scanner**: a constant combinator whose first section (switched off) holds the box: X, Y the north-west tile from the scanner, W, H its size.
Once a second it puts out the ore in the box by name, G ghosts (M: also so many tiles round the box), B water and cliffs,
E nests and worms (with E set in the order it looks for nests alone, for very wide boxes), N things of ours that stand there,
and A = 1 when something of ours stands on the probe tile U, V.

The smallest thing that grows: a deployer; a constant with X, Y, P=1, C=1, D=300; a scanner on the next site; a decider
"N = 0 and B = 0 and the stock holds what a cell costs" that adds one to its own output. Draw them as one cell, with a red wire from
deployer to deployer of the next cell, put the drawing as page 1 of a book into the first deployer. `designs/books` holds ready ones.
