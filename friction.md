# Friction with the toolkit

- The starter plant's water route failed ("shut out (M14)"), so the seed base was drawn by hand and pasted as blueprints.
- No rails, signals, stops or trains in the toolkit's language: the city's streets are this folder's own (`lib/rails.py`, geometry read from the game).
- A blueprint paste drops a splitter that lies over an existing belt: the belt cell has to be removed first.
- Changing a machine's recipe leaves its inserter holding the old item; `lib/g.py: recipe()` puts it back in storage.
