-- Two entities, two items, two recipes, one technology. Everything else is the game's own.
local dep = table.deepcopy(data.raw.container["steel-chest"])
dep.name = "blueprint-deployer"
dep.inventory_size = 1
dep.default_empty_slots_signal = nil
dep.minable = {mining_time = 0.2, result = "blueprint-deployer"}
dep.next_upgrade = nil
dep.fast_replaceable_group = nil
local scan = table.deepcopy(data.raw["constant-combinator"]["constant-combinator"])
scan.name = "area-scanner"
scan.minable = {mining_time = 0.1, result = "area-scanner"}
scan.fast_replaceable_group = nil
local di = table.deepcopy(data.raw.item["steel-chest"])
di.name, di.place_result, di.order = "blueprint-deployer", "blueprint-deployer", "z[a]"
local si = table.deepcopy(data.raw.item["constant-combinator"])
si.name, si.place_result, si.order = "area-scanner", "area-scanner", "z[b]"
data:extend{dep, scan, di, si,
  {type = "recipe", name = "blueprint-deployer", enabled = false, energy_required = 0.5,
   ingredients = {{type = "item", name = "iron-plate", amount = 8}, {type = "item", name = "electronic-circuit", amount = 5}, {type = "item", name = "iron-gear-wheel", amount = 2}},
   results = {{type = "item", name = "blueprint-deployer", amount = 1}}},
  {type = "recipe", name = "area-scanner", enabled = false, energy_required = 0.5,
   ingredients = {{type = "item", name = "copper-cable", amount = 5}, {type = "item", name = "electronic-circuit", amount = 5}},
   results = {{type = "item", name = "area-scanner", amount = 1}}},
  {type = "technology", name = "recursive-blueprints", icon = "__base__/graphics/technology/circuit-network.png", icon_size = 256,
   prerequisites = {"automation"},
   effects = {{type = "unlock-recipe", recipe = "blueprint-deployer"}, {type = "unlock-recipe", recipe = "area-scanner"},
     {type = "unlock-recipe", recipe = "constant-combinator"}, {type = "unlock-recipe", recipe = "decider-combinator"},
     {type = "unlock-recipe", recipe = "arithmetic-combinator"}},
   unit = {count = 50, time = 10, ingredients = {{"automation-science-pack", 1}}}}}
