-- Plays the real server with fake players.  Run from the project folder:  lune run tests/sim [seed]
local Mock = require("./roblox_mock")
local roblox = require("@lune/roblox")
local process = require("@lune/process")
local POS = Mock.position
local V3, CF = roblox.Vector3, roblox.CFrame

math.randomseed(tonumber(process.args[1]) or 1)
local passed = 0
local function check(name: string, ok: any, detail: any?)
	if #Mock.errors > 0 then
		error("SCRIPT ERROR before '" .. name .. "':\n" .. table.concat(Mock.errors, "\n---\n"))
	end
	if not ok then
		error("FAILED: " .. name .. " " .. tostring(detail or ""), 2)
	end
	passed += 1
end

local states, notes = {}, {}
Mock.sent = function(player, name, ...)
	if name == "State" then
		states[player.Name] = ...
	else
		notes[player.Name] = notes[player.Name] or {}
		table.insert(notes[player.Name], { ... })
	end
end
local function got(name: string, key: string): any
	for _, n in notes[name] or {} do
		if n[2] == key then
			return n
		end
	end
	return nil
end

local load = Mock.environment("server")
local Config = load("src/shared/Config.luau")
local Logic = load("src/shared/Logic.luau")
local World = load("src/server/World.luau")
load("src/server/Main.server.luau")
check("server starts", true)

local function join(name: string, id: number): any
	local p = Mock.newPlayer(name, id)
	local players = Mock.players
	table.insert(players, p)
	return p
end
local remotes = Mock.replicated:FindFirstChild("Remotes")
local action = Mock.signalOf(remotes:FindFirstChild("Action"), "OnServerEvent")
local function root(p): any
	return p.Character:FindFirstChild("HumanoidRootPart")
end
local function put(p, at)
	p.Character:PivotTo(CF.new(at + V3.new(0, 3, 0)))
end
-- walks in a straight line with the speed the server allows
local function walk(p, goal, limit: number?)
	local stop = Mock.clock() + (limit or 60)
	while Mock.clock() < stop do
		local r = root(p)
		local d = V3.new(goal.X - POS(r).X, 0, goal.Z - POS(r).Z)
		local step = p.Character:FindFirstChildOfClass("Humanoid").WalkSpeed * 0.05
		if d.Magnitude <= step then
			put(p, V3.new(goal.X, 0, goal.Z))
			Mock.run(0.05)
			return true
		end
		p.Character:PivotTo(CF.new(POS(r) + d.Unit * step))
		Mock.run(0.05)
	end
	return false
end
local function goofAt(zone: number): any
	local z = World.zones[zone]
	for _, m in Mock.workspace:GetChildren() do
		if m:HasTag("Goof") and World.inZone(z, POS(m.PrimaryPart)) then
			return m
		end
	end
	return nil
end
local function trigger(model, p)
	Mock.signalOf(model.PrimaryPart:FindFirstChildOfClass("ProximityPrompt"), "Triggered"):Fire(p)
	Mock.run(0.05)
end

local ana, ben = join("Ana", 1), join("Ben", 2)
for _, p in { ana, ben } do
	Mock.PlayerAdded:Fire(p)
end
Mock.run(4)
check("both play", states.Ana and states.Ben and ana.Character and ben.Character)
check("login reward", got("Ana", "login") and states.Ana.gems == 5)
check("own base", states.Ana.base ~= states.Ben.base)
local baseA, baseB = World.bases[states.Ana.base], World.bases[states.Ben.base]
check("starts at home", World.inBase(baseA, POS(root(ana))))

-- first goof, the whole way on foot
local z1 = World.zones[1]
walk(ana, V3.new(0, 0, 60))
walk(ana, V3.new(0, 0, z1.z))
local m = goofAt(1)
check("goofs lie in zone 1", m)
walk(ana, POS(m.PrimaryPart))
trigger(m, ana)
check("carries", states.Ana and got("Ana", "grab"))
walk(ana, z1.gate)
check("guard was too slow", not got("Ana", "caught"))
walk(ana, V3.new(0, 0, 60))
walk(ana, POS(baseA.cf))
Mock.run(0.5)
check("first deposit", states.Ana.stats.deposits == 1 and states.Ana.goofs == 1 and states.Ana.week > 0)
check("number one", states.Ana.place == 1 and got("Ben", "newKing"))
check("crown", ana.Character:FindFirstChild("KingCrown") ~= nil and ben.Character:FindFirstChild("KingCrown") == nil)
Mock.run(20)
walk(ana, baseA.collect)
Mock.run(0.5)
check("coins", states.Ana.coins > 0 and states.Ana.stats.collects >= 1)

-- treadmill
put(ben, World.treadmills[3])
Mock.run(30)
check("training", states.Ben.speed > 12 and ben.Character:FindFirstChildOfClass("Humanoid").WalkSpeed > 24, states.Ben.speed)

-- a slow player in the last zone is caught
local z6 = World.zones[6]
put(ana, z6.home + V3.new(0, 0, 10))
m = goofAt(6)
put(ana, POS(m.PrimaryPart))
Mock.run(0.1)
trigger(m, ana)
walk(ana, z6.gate, 6)
Mock.run(0.5)
check("caught in zone 6", got("Ana", "caught") and states.Ana.carrying == false)

-- teleporting home does not count at once
local before = states.Ana.stats.deposits
put(ana, z6.gate)
Mock.run(3)
m = goofAt(6)
put(ana, POS(m.PrimaryPart))
trigger(m, ana)
put(ana, POS(baseA.cf))
Mock.run(1)
check("teleport is refused at first", states.Ana.stats.deposits == before)
put(ana, V3.new(0, 0, 60)) -- outside, the goof is still in the hands
Mock.run(20)
put(ana, POS(baseA.cf))
Mock.run(1)
check("after a real way it counts", states.Ana.stats.deposits == before + 1)
check("rank up", got("Ana", "rankup"))

-- beginners are safe
local function baseGoof(b): any
	return b.folder:GetChildren()[1]
end
put(ben, POS(baseA.cf))
trigger(baseGoof(baseA), ben)
check("beginner cannot rob", got("Ben", "needRank"))

-- both become rich in glory by quests of the test: earn until bronze
local function farm(p, name, zone, enough)
	for _ = 1, 60 do
		if enough() then
			return
		end
		Mock.run(8)
		local model = goofAt(zone)
		put(p, POS(model.PrimaryPart))
		trigger(model, p)
		put(p, V3.new(0, 0, 60))
		Mock.run(20)
		local b = World.bases[states[name].base]
		put(p, POS(b.cf))
		Mock.run(1)
	end
end
farm(ana, "Ana", 6, function()
	return Logic.rankLevel(states.Ana.glory) >= 4 and states.Ana.stats.deposits >= 6
end)
farm(ben, "Ben", 6, function()
	return states.Ben.week > states.Ana.week + 900 and states.Ben.stats.deposits >= 9
end)
check("both bronze", Logic.rankLevel(states.Ana.glory) >= 4 and Logic.rankLevel(states.Ben.glory) >= 4, states.Ana.glory .. " " .. states.Ben.glory)
check("full base swaps", states.Ben.goofs == 8 and (got("Ben", "swapped") or got("Ben", "fullSold")))
check("Ben took over", states.Ben.place == 1 and got("Ana", "overtaken") and got("Ben", "placeUp"))

-- robbery, slap, second robbery, insurance
notes = {}
local count = states.Ana.goofs
put(ana, V3.new(0, 0, 60))
put(ben, POS(baseA.cf))
m = baseGoof(baseA)
put(ben, POS(m.PrimaryPart))
trigger(m, ben)
Mock.run(0.5)
check("alarm", got("Ana", "alarm") and states.Ben.carrying)
put(ben, V3.new(0, 0, 40))
ana.Character:PivotTo(CF.lookAt(V3.new(0, 3, 45), V3.new(0, 3, 40)))
Mock.signalOf(ana.Backpack:FindFirstChildOfClass("Tool"), "Activated"):Fire()
Mock.run(0.5)
check("slap saves the goof", got("Ana", "defended") and not states.Ben.carrying and states.Ana.goofs == count)
put(ben, POS(m.PrimaryPart))
trigger(baseGoof(baseA), ben)
Mock.run(15)
local coins = states.Ana.coins
put(ben, POS(baseB.cf))
Mock.run(1)
check("robbed with insurance", got("Ana", "robbed") and states.Ana.goofs == count - 1 and states.Ana.coins > coins)
check("steal counted", states.Ben.stats.steals == 1)

-- shield
put(ben, V3.new(0, 0, 60))
put(ana, baseA.shieldPad)
Mock.run(1)
check("shield", got("Ana", "shieldOn"))
m = baseGoof(baseA)
put(ben, POS(m.PrimaryPart))
trigger(m, ben)
check("shield blocks", got("Ben", "shielded"))

-- wishes: good ones, bad ones and nonsense
notes = {}
put(ana, baseA.collect)
Mock.run(90)
for _, bad in { { "upgrade", "hack" }, { "upgrade", 5 }, { "quest", "x" }, { "quest", 99 }, { "quest", 1.5 }, { "trail", {} }, { "code", 5 }, { 7, 7 }, { "nope" } } do
	action:Fire(ana, bad[1], bad[2])
end
Mock.run(1.1)
action:Fire(ana, "upgrade", "train")
action:Fire(ana, "code", " goofy ")
action:Fire(ana, "code", "GOOFY")
Mock.run(1.1)
check("upgrade", states.Ana.up.train == 1)
check("code only once", got("Ana", "codeOk") and got("Ana", "codeUsed"))
local gems = states.Ana.gems
action:Fire(ana, "trail", "mint")
Mock.run(0.5)
check("trail", states.Ana.trail == "mint" and states.Ana.gems == gems - 25 and root(ana):FindFirstChild("GoofTrail"))
put(ana, World.treadmills[1]) -- finish at least the easy quest, whatever it is
Mock.run(95)
for _ = 1, 6 do
	put(ana, baseA.collect)
	Mock.run(1)
	put(ana, V3.new(0, 0, 60))
	Mock.run(21)
end
for i = 1, 3 do
	if states.Ana.daily.quests[i].have >= states.Ana.daily.quests[i].goal then
		action:Fire(ana, "quest", i)
		action:Fire(ana, "quest", i)
	end
end
Mock.run(0.5)
local rewards = 0
for _, n in notes.Ana do
	rewards += if n[2] == "questReward" then 1 else 0
end
local claimed = 0
for i = 1, 3 do
	claimed += if states.Ana.daily.quests[i].claimed then 1 else 0
end
check("quests pay once", rewards == claimed and claimed >= 1, rewards .. " " .. claimed)
put(ana, baseA.collect)
Mock.run(60 * 10)
local cost = Logic.rebirthCost(0)
check("rich enough", states.Ana.coins >= cost, states.Ana.coins)
local kept = states.Ana.goofs
put(ana, V3.new(0, 0, 60))
Mock.run(0.5)
action:Fire(ana, "rebirth")
Mock.run(0.5)
check("rebirth", states.Ana.rebirths == 1 and states.Ana.goofs == kept and states.Ana.up.train == 0 and states.Ana.coins < cost)

-- one hour with all events and boards
notes = {}
Mock.run(3600, 0.1)
for _, e in Config.Events do
	check("event " .. e.key, got("Ben", "event_" .. e.key))
end
check("world board", #states.Ben.worldWeek == 2 and states.Ben.worldWeek[1].value >= states.Ben.worldWeek[2].value)

-- leave and come back
local saved = states.Ben
table.remove(Mock.players, 2)
ben.Parent = nil
Mock.PlayerRemoving:Fire(ben)
Mock.run(700)
notes = {}
ben = join("Ben", 2)
Mock.PlayerAdded:Fire(ben)
Mock.run(5)
check("save works", states.Ben.glory == saved.glory and states.Ben.goofs == saved.goofs and states.Ben.gems == saved.gems)
check("offline income", got("Ben", "offline"))
check("no second login reward", not got("Ben", "login"))

-- next week: new ranking, reward for the old one
table.remove(Mock.players, 2)
Mock.PlayerRemoving:Fire(ben)
Mock.run(1)
Mock.epoch += 7 * 86400
Mock.run(5)
check("week starts at zero", states.Ana.week == 0 and states.Ana.glory > 0)
notes = {}
ben = join("Ben", 2)
Mock.PlayerAdded:Fire(ben)
Mock.run(5)
local reward = got("Ben", "weekReward")
check("reward for last week", reward and reward[3] >= 1 and reward[4] >= 600)

-- shutdown saves everybody
for _, f in Mock.closers do
	Mock.task.spawn(f)
end
Mock.run(30)
local store = Mock.stores["Players_" .. Config.DataVersion]
check("released", store.u1.lock == nil and store.u2.lock == nil)
print(passed .. " checks passed")
