-- The floor of station, laid as foundation ghosts before its paste: ARGS surface=platform-N. Written by its make script.
-- The hub builds no floor that would close a ring round empty space, so the holes are filled; and a collector standing
-- while floor is still laid round it can jam for good, so the floor goes first.
local s, n = game.surfaces[ARGS.kv.surface], 0
for _, r in ipairs{{-10, -8, -1, -6}, {4, -8, 9, -6}, {1, -7, 3, 7}, {-5, -5, 0, 8}, {4, -5, 4, 7}, {-7, -4, -6, 1}, {5, -4, 7, -3}, {5, -2, 6, 3}, {-8, -1, -8, 1}, {-10, 4, -6, 6}, {5, 5, 8, 7}, {-7, 7, -6, 9}, {1, 8, 2, 10}, {-5, 9, -2, 9}, {0, 9, 0, 10}, {-4, 10, -2, 10}} do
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
