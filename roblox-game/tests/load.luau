-- Loads the game's modules in Lune, outside of Roblox.
local fs = require("@lune/fs")
local luau = require("@lune/luau")
local roblox = require("@lune/roblox")

local env = { Color3 = roblox.Color3, Vector2 = roblox.Vector2, Vector3 = roblox.Vector3, CFrame = roblox.CFrame, UDim2 = roblox.UDim2, UDim = roblox.UDim, Enum = roblox.Enum, Instance = roblox.Instance, ColorSequence = roblox.ColorSequence, NumberSequence = roblox.NumberSequence }
local cache = {}
local M = { env = env }
function M.load(path: string): any
	if cache[path] then
		return cache[path]
	end
	local dir = string.match(path, "^(.*)/") :: string
	local e = table.clone(env) :: any
	e.script = { Parent = setmetatable({}, { __index = function(_, k)
		return dir .. "/" .. k .. ".luau"
	end }) }
	e.require = M.load
	local f = luau.load(luau.compile(fs.readFile(path)), { debugName = path, environment = e })
	local result = f()
	cache[path] = result
	return result
end
return M
