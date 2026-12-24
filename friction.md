# Friction with the toolkit
- `fk sim play` looks at its waits every 10 s; a speedrun wants less. `run.py` wraps the CLI with a 2 s look.
- A pasted pole joins any pole in reach that the paste does not list, so a later paste can merge two nets; a `power=ID` attribute on the poles prevents it.
- `sim play` takes one plan and one folder: chaining two plans needs a `save` in the first and `from` in the second, and a play killed from outside leaves the folder busy until its process is gone.
- `carry` of an item the network does not hold yet is given up instead of waiting.
- `fk alerts` tells of an attack only once things are lost; a wait on "an enemy group is coming" would help a guard.
