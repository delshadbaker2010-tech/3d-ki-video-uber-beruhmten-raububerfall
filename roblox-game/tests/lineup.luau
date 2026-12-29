-- Puts all goofs, mutations and guards in a row for a picture: lune run tests/lineup <file>
local process = require("@lune/process")
local fs = require("@lune/fs")
local serde = require("@lune/serde")
local roblox = require("@lune/roblox")
local M = require("./load")
local Config = M.load("src/shared/Config.luau")
local Builder = M.load("src/shared/GoofBuilder.luau")
local CF = roblox.CFrame
local parts, labels = {}, {}
local function add(model)
	for _, d in model:GetDescendants() do
		if d:IsA("Part") and d.Transparency < 1 then
			table.insert(parts, { cf = { d.CFrame:GetComponents() }, s = { d.Size.X, d.Size.Y, d.Size.Z }, c = { d.Color.R * 255, d.Color.G * 255, d.Color.B * 255 }, t = 0, k = d.Shape.Name, m = d.Material.Name })
		end
	end
end
for id in Config.Goofs do
	local column, line = (id - 1) % 8, (id - 1) // 8
	add(Builder.build(id, "none", CF.new(column * -7, Builder.lift(id) + line * 9, 0), false))
end
for i, m in { "none", "gold", "neon", "rainbow" } do
	add(Builder.build(2, m, CF.new(8 + i * 6, Builder.lift(2), 0), false))
	add(Builder.build(16, m, CF.new(8 + i * 6, Builder.lift(16) + 9, 0), false))
end
for z = 1, 6 do
	add(Builder.guard(z, CF.new(-(z - 1) * 12 + 5, Builder.GuardLift + 30, 0)))
end
fs.writeFile(process.args[1], serde.encode("json", { parts = parts, labels = labels }))
