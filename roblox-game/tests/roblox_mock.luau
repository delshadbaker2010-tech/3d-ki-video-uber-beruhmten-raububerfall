-- A small fake of Roblox for Lune: real instances and properties, own signals, services and a virtual clock.
local roblox = require("@lune/roblox")
local M = {}
M.errors = {} :: { string }

-- Virtual time -----------------------------------------------------------------------------
local now = 1000
M.epoch = 1767571200 + 3600 -- a Monday
local sleeping: { { at: number, co: thread, n: number, args: { any } } } = {}
local counter = 0
local function resume(co: thread, ...)
	local ok, err = coroutine.resume(co, ...)
	if not ok then
		table.insert(M.errors, debug.traceback(co, tostring(err)))
	end
end
local task = {}
function task.wait(t: number?)
	counter += 1
	table.insert(sleeping, { at = now + math.max(t or 0, 1 / 60), co = coroutine.running(), n = counter, args = {} })
	local start = now
	coroutine.yield()
	return now - start
end
function task.spawn(f: any, ...)
	local co = if type(f) == "thread" then f else coroutine.create(f)
	resume(co, ...)
	return co
end
function task.defer(f: any, ...)
	return task.delay(0, f, ...)
end
function task.delay(t: number, f: any, ...)
	counter += 1
	local co = coroutine.create(f)
	table.insert(sleeping, { at = now + t, co = co, n = counter, args = { ... } })
	return co
end
M.task = task
M.frame = {} :: { (number) -> () }
function M.run(seconds: number, dt: number?)
	local step = dt or 0.05
	local stop = now + seconds
	while now < stop - 1e-9 do
		now += step
		local due = {}
		for i = #sleeping, 1, -1 do
			if sleeping[i].at <= now then
				table.insert(due, table.remove(sleeping, i))
			end
		end
		table.sort(due, function(a, b)
			return if a.at ~= b.at then a.at < b.at else a.n < b.n
		end)
		for _, d in due do
			resume(d.co, table.unpack(d.args))
		end
		for _, s in M.frame do
			(s :: any):Fire(step)
		end
	end
end
function M.clock()
	return now
end

-- Signals ------------------------------------------------------------------------------------
local function signal()
	local s = { list = {} }
	function s:Connect(f)
		local c = { f = f }
		function c.Disconnect()
			c.f = nil
		end
		table.insert(s.list, c)
		return c
	end
	function s:Once(f)
		local c
		c = s:Connect(function(...)
			c.Disconnect()
			f(...)
		end)
		return c
	end
	function s:Fire(...)
		for _, c in table.clone(s.list) do
			if c.f then
				task.spawn(c.f, ...)
			end
		end
	end
	return s
end
M.signal = signal

-- Lune hands out new wrappers, so instances are recognised by a hidden attribute.
local signals: { [string]: any } = {}
local ids = 0
local function idOf(inst: any): string
	local id = inst:GetAttribute("MockId")
	if not id then
		ids += 1
		id = "i" .. ids
		inst:SetAttribute("MockId", id)
	end
	return id
end
function M.signalOf(inst: any, name: string): any
	local key = idOf(inst) .. name
	if not signals[key] then
		signals[key] = signal()
	end
	return signals[key]
end
local function event(class: string, name: string)
	roblox.implementProperty(class, name, function(inst)
		return M.signalOf(inst, name)
	end)
end
for _, pair in {
	{ "ProximityPrompt", "Triggered" }, { "Tool", "Activated" }, { "Humanoid", "Died" }, { "Player", "CharacterAdded" }, { "Player", "CharacterRemoving" },
	{ "Instance", "ChildAdded" }, { "Instance", "DescendantAdded" }, { "Instance", "DescendantRemoving" }, { "GuiButton", "Activated" }, { "Sound", "Ended" },
	{ "RemoteEvent", "OnClientEvent" }, { "RemoteEvent", "OnServerEvent" },
} do
	event(pair[1], pair[2])
end
local method = roblox.implementMethod
method("Instance", "WaitForChild", function(inst, name)
	local c = inst:FindFirstChild(name)
	assert(c, "WaitForChild: no " .. name .. " in " .. inst.Name)
	return c
end)
method("Instance", "GetPropertyChangedSignal", function(inst, name)
	return M.signalOf(inst, "Changed" .. name)
end)
method("RemoteEvent", "FireClient", function(inst, player, ...)
	M.sent(player, inst.Name, ...)
end)
method("RemoteEvent", "FireAllClients", function(inst, ...)
	for _, p in M.players do
		M.sent(p, inst.Name, ...)
	end
end)
method("RemoteEvent", "FireServer", function(inst, ...)
	M.signalOf(inst, "OnServerEvent"):Fire(M.localPlayer, ...)
end)
method("Sound", "Play", function(inst)
	M.sounds[inst.SoundId] = (M.sounds[inst.SoundId] or 0) + 1
end)
method("ParticleEmitter", "Emit", function() end)
method("BasePart", "ApplyImpulse", function() end)
roblox.implementProperty("Attachment", "WorldPosition", function(inst)
	return inst.Position
end, function(inst, v)
	inst.Position = v
end)
method("Model", "GetPivot", function(inst)
	local p = inst.PrimaryPart or inst:FindFirstChild("HumanoidRootPart")
	return p.CFrame
end)
method("Model", "PivotTo", function(inst, cf)
	local offset = cf * inst:GetPivot():Inverse()
	for _, d in inst:GetDescendants() do
		if d:IsA("BasePart") then
			d.CFrame = offset * d.CFrame
		end
	end
end)
M.sounds = {}
M.screen = roblox.Vector2.new(1280, 720)
M.players = {} :: { any }
M.sent = function(_player: any, _name: string, ...: any) end

-- Data stores ------------------------------------------------------------------------------------
M.stores = {} :: { [string]: { [string]: any } }
local function copy(v: any): any
	if type(v) ~= "table" then
		assert(type(v) ~= "userdata", "userdata cannot be saved")
		return v
	end
	local out = {}
	local array, dict = false, false
	for k, x in v do
		if type(k) == "number" then array = true else dict = true end
		out[k] = copy(x)
	end
	assert(not (array and dict), "mixed tables cannot be saved")
	return out
end
local DataStoreService = {}
function DataStoreService:GetDataStore(name)
	M.stores[name] = M.stores[name] or {}
	local data = M.stores[name]
	return {
		UpdateAsync = function(_, key, f)
			local new = f(copy(data[key]))
			if new == nil then
				return nil
			end
			data[key] = copy(new)
			return copy(new)
		end,
	}
end
function DataStoreService:GetOrderedDataStore(name)
	M.stores[name] = M.stores[name] or {}
	local data = M.stores[name]
	return {
		SetAsync = function(_, key, value)
			assert(value == math.floor(value) and value >= 0, "ordered stores need whole numbers")
			data[key] = value
		end,
		GetSortedAsync = function(_, up, count)
			assert(count <= 100)
			local rows = {}
			for k, v in data do
				table.insert(rows, { key = k, value = v })
			end
			table.sort(rows, function(a, b)
				return if up then a.value < b.value else a.value > b.value
			end)
			while #rows > count do
				table.remove(rows)
			end
			return { GetCurrentPage = function()
				return rows
			end }
		end,
	}
end

function M.position(x: any): any
	if type(x) == "userdata" and roblox.Instance and pcall(function()
		return x.ClassName
	end) and x.ClassName ~= nil and x:IsA("BasePart") then
		return x.CFrame.Position
	end
	return x.Position
end

-- Services -------------------------------------------------------------------------------------------
local function folder(name: string): any
	local f = roblox.Instance.new("Folder")
	f.Name = name
	return f
end
local workspaceFolder = folder("Workspace")
folder("Terrain").Parent = workspaceFolder
local camera = { CFrame = roblox.CFrame.new(0, 10, 0) }
local serverWorkspace = setmetatable({}, {
	__index = function(_, k)
		if k == "Terrain" then
			return workspaceFolder:FindFirstChild("Terrain")
		elseif k == "CurrentCamera" then
			return camera
		elseif k == "GetServerTimeNow" then
			return function()
				return M.epoch + now
			end
		end
		local v = (workspaceFolder :: any)[k]
		if type(v) == "function" then
			return function(_, ...)
				return v(workspaceFolder, ...)
			end
		end
		return v
	end,
})
M.workspace = workspaceFolder
M.replicated = folder("ReplicatedStorage")
M.lighting = folder("Lighting")
M.soundService = folder("SoundService")

M.playerFolder = folder("Players")
local fs = require("@lune/fs")
local luau = require("@lune/luau")

local tagged = {
	AddTag = function(_, inst, tag)
		inst:AddTag(tag)
	end,
	GetTagged = function(_, tag)
		local out = {}
		for _, d in workspaceFolder:GetDescendants() do
			if d:HasTag(tag) then
				table.insert(out, d)
			end
		end
		return out
	end,
	GetInstanceRemovedSignal = function()
		return signal()
	end,
}

M.PlayerAdded, M.PlayerRemoving = signal(), signal()
M.closers = {}

-- side = "server" or "client". The source gets one text change: "workspace" as a parent becomes the real folder,
-- because Lune cannot put an instance into the fake workspace table.
function M.environment(side: string, localPlayer: any?): any
	M.localPlayer = localPlayer or M.localPlayer
	local heartbeat = signal()
	table.insert(M.frame, heartbeat)
	local services: any = {
		ReplicatedStorage = setmetatable({}, {
			__index = function(_, k)
				if k == "WaitForChild" then
					return function(_, name)
						if name == "Shared" then
							return setmetatable({}, { __index = function(_, m)
								return "src/shared/" .. m .. ".luau"
							end })
						end
						return M.replicated:FindFirstChild(name)
					end
				end
				return (M.replicated :: any)[k]
			end,
		}),
		Lighting = M.lighting,
		SoundService = M.soundService,
		CollectionService = tagged,
		DataStoreService = DataStoreService,
		HttpService = { GenerateGUID = function()
			return side .. tostring(math.random())
		end },
		RunService = { Heartbeat = heartbeat, RenderStepped = heartbeat, IsStudio = function()
			return false
		end },
		Players = {
			PlayerAdded = M.PlayerAdded, PlayerRemoving = M.PlayerRemoving, LocalPlayer = localPlayer,
			GetPlayers = function()
				return M.players
			end,
			GetPlayerByUserId = function(_, id)
				for _, p in M.players do
					if p.UserId == id then
						return p
					end
				end
				return nil
			end,
			GetNameFromUserIdAsync = function(_, id)
				return "User" .. id
			end,
			CreateHumanoidModelFromUserIdAsync = function()
				error("no avatars here")
			end,
		},
		ContentProvider = { PreloadAsync = function() end },
		LocalizationService = { RobloxLocaleId = M.locale or "de-de" },
		ProximityPromptService = { PromptShown = signal() },
		TweenService = { Create = function(_, inst, _, goal)
			local done = signal()
			return { Completed = done, Play = function()
				for k, v in goal do
					inst[k] = v
				end
				task.delay(0.4, function()
					done:Fire()
				end)
			end }
		end },
	}
	local env: any = {
		game = { GetService = function(_, name)
			return services[name] or error("service " .. name)
		end, BindToClose = function(_, f)
			table.insert(M.closers, f)
		end },
		workspace = serverWorkspace,
		task = task,
		os = { clock = function()
			return now
		end, time = function()
			return math.floor(M.epoch + now)
		end },
		warn = function(...)
			print("warn", ...)
		end,
		Random = { new = function()
			return {
				NextNumber = function(_, a, b)
					return (a or 0) + math.random() * ((b or 1) - (a or 0))
				end,
				NextInteger = function(_, a, b)
					return math.random(a, b)
				end,
			}
		end },
		TweenInfo = { new = function() end },
		NumberRange = roblox.NumberRange, NumberSequenceKeypoint = roblox.NumberSequenceKeypoint,
		typeof = function(v)
			return (roblox :: any).typeof and (roblox :: any).typeof(v) or typeof(v)
		end,
	}
	for _, k in { "Color3", "Vector2", "Vector3", "CFrame", "UDim2", "UDim", "Enum", "Instance", "ColorSequence", "NumberSequence" } do
		env[k] = (roblox :: any)[k]
	end
	local cache = {}
	local function load(path: string): any
		if cache[path] then
			return cache[path].value
		end
		local dir = string.match(path, "^(.*)/") :: string
		local e = table.clone(env)
		e.script = { Parent = setmetatable({}, { __index = function(_, k)
			return dir .. "/" .. k .. ".luau"
		end }) }
		e.require = load
		e.WORLD = workspaceFolder
		local source = string.gsub(fs.readFile(path), "%.Parent = workspace\n", ".Parent = WORLD\n")
		source = string.gsub(source, "IsDescendantOf%(workspace%)", "IsDescendantOf(WORLD)")
		source = string.gsub(source, "%.Parent = ReplicatedStorage\n", ".Parent = REPLICATED\n")
		e.REPLICATED = M.replicated
		-- Lune does not derive Position from CFrame, so reading it goes through a helper.
		local lines = string.split(source, "\n")
		for i, line in lines do
			if not string.find(line, "^%s*[%w_]+%.Position[^=]*=[^=]") then
				lines[i] = string.gsub(line, "([%a_][%w_%.]*)%.Position%f[%W]", "POS(%1)")
				lines[i] = string.gsub(lines[i], "([^%w_])(%b())%.Position%f[%W]", "%1POS%2")
			end
		end
		source = table.concat(lines, "\n")
		source = string.gsub(source, "([%a_][%w_%.]*)%.AbsoluteSize", "SIZE(%1)")
		source = string.gsub(source, "([%a_][%w_%.]*)%.AbsolutePosition", "PLACE(%1)")
		source = string.gsub(source, "%b()%.AssemblyMass", "1")
		e.POS = M.position
		e.SIZE = function(x)
			return if x:IsA("ScreenGui") then M.screen else roblox.Vector2.new(190, 40)
		end
		e.PLACE = function(x)
			return if x:IsA("ScreenGui") then roblox.Vector2.new(0, 0) else roblox.Vector2.new(20, 200)
		end
		local value = luau.load(luau.compile(source), { debugName = path, environment = e })()
		cache[path] = { value = value }
		return value
	end
	return load
end

-- A fake player with a character that the test moves around.
function M.newPlayer(name: string, id: number): any
	local p = roblox.Instance.new("Player" :: any) :: any
	p.Name = name
	p.DisplayName = name
	p.UserId = id
	p.Parent = M.playerFolder
	for _, c in { "Backpack", "PlayerGui" } do
		local f = roblox.Instance.new(c :: any)
		f.Parent = p
	end
	return p
end
method("Player", "Kick", function(inst, text)
	table.insert(M.errors, "kicked " .. inst.Name .. ": " .. text)
end)
method("Player", "LoadCharacterAsync", function(inst)
	local player
	for _, p in M.players do
		if p == inst then
			player = p
		end
	end
	if player.Character then
		M.signalOf(player, "CharacterRemoving"):Fire(player.Character)
		player.Character:Destroy()
	end
	local character = roblox.Instance.new("Model")
	character.Name = player.Name
	local base = player.RespawnLocation
	for _, spec in { { "HumanoidRootPart", 0 }, { "Head", 1.5 } } do
		local part = roblox.Instance.new("Part")
		part.Name = spec[1] :: string
		part.Size = roblox.Vector3.new(2, if spec[2] == 0 then 2 else 1, 1)
		part.CFrame = base.CFrame * roblox.CFrame.new(0, 3 + spec[2] :: number, 0)
		part.Parent = character
	end
	character.PrimaryPart = character:FindFirstChild("HumanoidRootPart")
	local h = roblox.Instance.new("Humanoid")
	h.Health, h.WalkSpeed = 100, 16
	h.Parent = character
	character.Parent = workspaceFolder
	player.Character = character
	M.signalOf(player, "CharacterAdded"):Fire(character)
end)

return M
