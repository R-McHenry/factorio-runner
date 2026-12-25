# What of the toolkit got in the way
- `fk sim ... carry` (lua/carry.lua) cannot take things out of the spidertron's trunk: "no inventory" (it takes `chest` for a container; the trunk is `spider_trunk`).
- `lua/carry.lua` says `asked` even when the item lies in no network; `stock` 0 is in the answer, but a caller that reads `ok` alone waits for ever.
- A chest that robots can build at 55 cells but not reach at 25 looks whole. A word in the answer of `carry`/`stock` ("lies outside every port's logistic range") would have saved an hour of game.
- The toolkit's plans are written ahead; this run wanted a loop that looks and decides, so it drives the game by its own RCON client (`game.py`) and uses the toolkit for the server, saves, the map and `carry`.
- A platform's floor: a tile ghost that would enclose empty space is never built and never refused. A drawing check ("this floor has a hole at x,y"; "this underground pair crosses empty space") would have saved an hour.
- `lua/carry.lua` asks and the request waits for ever; after 200 such requests (rounds for 100 guns, plates for 16 benches) a rocket's cargo waits at the back of the queue. A priority, or a way to list and drop requests by age, would have saved several lines of play. Here every open request is simply destroyed before a rocket is loaded.
- Requests left behind by a job that was given up go on occupying robots, and nothing lists them. A `sim` command that shows what each robot is doing, and one that can cancel requests in an area, would have found this run's largest waste in one call.
