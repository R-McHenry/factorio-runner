# Friction met in the toolkit (run 18)
- `write_layout`/`merge` refuses parts with different cover roots; every script here flattens to one cover first (`isle.flat`).
- One lane cannot be split between two consumers that take different pairs of items, and the refusal does not say that this is why; separate ports solved it.
- An assembler whose recipe is changed in place leaves its hand holding the old item, and the hand then waits for ever. Taking the arm down whole is the only way found.
- `fk sim play` in the foreground holds the shell for the length of the play; `--background` with `fk sim status` is the way.
- `fk alerts` said nothing while a mine ran dry and every lab starved: the only line was the reactor's "no fuel", which is normal while it is hot.
- `python -m fk` works from the toolkit's root only.
