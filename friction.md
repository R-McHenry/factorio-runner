# Friction with the toolkit

- The toolkit has no way to say "this belt reads its contents" or "this decider has these conditions" through its layout form in the
  shape I needed, so cells are drawn in Python (`tools/cells.py`) and turned into blueprint strings directly. Only the reactor
  is an fk design. (I did not search every page of the help; there may be a way.)
- `from fk.api import *` brings in a name `seed`, which hides a script's own module `seed`. Import by name.
- Entities of a local mod are unknown to the catalog, so sizes of mod things have to be given by hand.
