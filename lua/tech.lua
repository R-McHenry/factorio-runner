-- everything still to research before each word: its packs, count, and trigger
local f = game.forces.player local seen, out = {}, {}
local function go(n) if seen[n] then return end seen[n] = true local t = f.technologies[n] if not t then rcon.print("NO TECH " .. n) return end if t.researched then return end
  for k in pairs(t.prerequisites) do go(k) end
  local p = {} for _, i in pairs(t.research_unit_ingredients) do p[#p + 1] = i.name:sub(1, 4) end
  local tr = t.prototype.research_trigger
  out[#out + 1] = n .. "[" .. (tr and ("TRIGGER " .. serpent.line(tr)) or (t.research_unit_count .. "x" .. t.research_unit_energy / 60 .. "s " .. table.concat(p, "+"))) .. "]" end
for _, w in ipairs(ARGS.words) do go(w) end rcon.print(table.concat(out, "\n"))
