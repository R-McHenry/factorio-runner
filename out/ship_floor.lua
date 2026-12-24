-- The floor of ship, laid as foundation ghosts before its paste: ARGS surface=platform-N. Written by its make script.
-- The hub builds no floor that would close a ring round empty space, so the holes are filled; and a collector standing
-- while floor is still laid round it can jam for good, so the floor goes first.
local s, n = game.surfaces[ARGS.kv.surface], 0
for _, r in ipairs{{-9, -14, -2, -13}, {0, -14, 10, -1}, {-8, -12, -2, 10}, {-10, -11, -9, -9}, {-1, -11, -1, 20}, {-13, -10, -12, -9}, {-11, -9, -11, -9}, {-9, -8, -9, 10}, {11, -7, 11, -5}, {12, -6, 13, -5}, {0, 0, 7, 4}, {0, 5, 5, 18}, {7, 5, 9, 10}, {-3, 11, -2, 18}, {-9, 12, -4, 20}, {6, 12, 8, 20}, {-2, 19, -2, 20}, {0, 19, 1, 20}, {3, 19, 5, 20}} do
  for x = r[1], r[3] do
    for y = r[2], r[4] do
      if s.get_tile(x, y).name == "empty-space" then
        s.create_entity{name = "tile-ghost", inner_name = "space-platform-foundation", position = {x + 0.5, y + 0.5}, force = "player"}
        n = n + 1
      end
    end
  end
end
rcon.print(n .. " floor ghosts")
