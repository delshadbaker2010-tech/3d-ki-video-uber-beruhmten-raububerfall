-- Run from the project folder:  lune run tests/logic
local M = require("./load")
local Config = M.load("src/shared/Config.luau")
local Logic = M.load("src/shared/Logic.luau")
local Strings = M.load("src/shared/Strings.luau")

local passed = 0
local function check(name: string, ok: boolean)
	if not ok then
		error("FAILED: " .. name, 2)
	end
	passed += 1
end
local DAY = 86400
local MONDAY = 1767571200 -- Monday 5 January 2026, 00:00 UTC

-- time
check("week starts on monday", Logic.weekId(MONDAY) == Logic.weekId(MONDAY - 1) + 1)
check("week lasts until sunday", Logic.weekId(MONDAY) == Logic.weekId(MONDAY + 7 * DAY - 1))
check("week end", Logic.weekEnds(MONDAY + 5) == MONDAY + 7 * DAY)

-- content
check("24 goofs", #Config.Goofs == 24)
for id, goof in Config.Goofs do
	check("goof order " .. id, (goof.zone - 1) * 4 + goof.tier == id)
end

-- rolling follows the weights
local counts = { 0, 0, 0, 0 }
for i = 0, 9999 do
	counts[Logic.rollGoof(1, i / 10000)] += 1
end
check("weights", counts[1] == 6000 and counts[2] == 2800 and counts[3] == 1000 and counts[4] == 200)
check("minimum tier", Logic.rollGoof(2, 0, 3) == 7 and Logic.rollGoof(2, 0.9999, 3) == 8)
local gold = 0
for i = 0, 9999 do
	gold += if Logic.rollMutation(1, i / 10000, false) == "gold" then 1 else 0
end
check("gold chance", math.abs(gold - 800) <= 2)
check("golden grab", Logic.rollMutation(1, 0.99, true) == "gold" and Logic.rollMutation(1, 0.001, true) == "rainbow")

-- ranks
local before = -1
for level = 1, 60 do
	local t = Logic.rankThreshold(level)
	check("threshold rises", t > before)
	check("level at threshold", Logic.rankLevel(t) == level)
	check("level below", level == 1 or Logic.rankLevel(t - 1) == level - 1)
	before = t
end
local tier, name = Logic.rankInfo(4)
check("bronze I", tier == 2 and name == "I")
tier, name = Logic.rankInfo(33)
check("stars after mythic", tier == 10 and name == "★3")

-- standings
local list = Logic.standings({ { id = 1, glory = 5, since = 9 }, { id = 2, glory = 9, since = 5 }, { id = 3, glory = 9, since = 2 } })
check("order and tie", list[1].id == 3 and list[2].id == 2 and list[3].id == 1)
check("catch up", Logic.catchUp(1) == 1 and Logic.catchUp(3) == 1.1 and Logic.catchUp(50) == 1 + Config.CatchUpMax)
check("week gems", Logic.weekGems(1) == 1000 and Logic.weekGems(3) == 400 and Logic.weekGems(100) == 75 and Logic.weekGems(101) == 0 and Logic.weekGems(0) == 0)

-- money
local d = Logic.newData()
d.goofs = { { id = 1, m = "none" }, { id = 5, m = "gold" } }
d.lastSeen = 1000
check("income", Logic.goofIncome(d.goofs[1]) == 1 and Logic.goofIncome(d.goofs[2]) == 16)
check("offline", Logic.offline(d, 1000 + 600) == 17 * 600 * 0.5)
check("offline cap", Logic.offline(d, 1000 + 99 * DAY) == 17 * Config.OfflineCap * 0.5)
check("offline short", Logic.offline(d, 1010) == 0)
check("clock turned back", Logic.offline(d, 10) == 0)
check("upgrade max", Logic.upgradeCost("slots", 12) == nil and Logic.upgradeCost("hack", 0) == nil)

-- quests
for seed = 1, 300 do
	local rng = seed
	local function random(n: number): number
		rng = (rng * 1103515245 + 12345) % 2147483648
		return rng // 65536 % n + 1
	end
	local quests = Logic.rollQuests(random, seed % 2 == 0)
	check("three quests", #quests == 3 and quests[1].kind ~= quests[2].kind and quests[2].kind ~= quests[3].kind)
	if seed % 2 == 1 then
		check("no pvp for beginners", quests[3].kind ~= "steal" and quests[3].kind ~= "meteor")
	end
end
local function one()
	return 1
end
check("first day", Logic.newDay(d, MONDAY, one) and not Logic.newDay(d, MONDAY + 100, one) and Logic.newDay(d, MONDAY + DAY, one))
check("progress", #Logic.progress(d, "deposit", 4) == 0 and #Logic.progress(d, "deposit", 3) == 1 and #Logic.progress(d, "deposit", 1) == 0)
check("progress is capped", d.daily.quests[1].have == 5)

-- login streak
local l = Logic.newData()
check("day 1", Logic.login(l, MONDAY) == 5)
check("only once a day", Logic.login(l, MONDAY + 50) == nil)
check("day 2", Logic.login(l, MONDAY + DAY) == 10)
check("day 3", Logic.login(l, MONDAY + 2 * DAY) == 15)
check("one missed day keeps the step", Logic.login(l, MONDAY + 4 * DAY) == 15 and l.login.streak == 3)
Logic.login(l, MONDAY + 60 * DAY)
check("long break costs one step", l.login.streak == 2)

-- old saves
local old = Logic.reconcile({ coins = 7, up = { train = 3 } }, Logic.newData())
check("reconcile", old.coins == 7 and old.up.train == 3 and old.up.luck == 0 and old.week.glory == 0)

-- numbers
for _, pair in { { 0, "0" }, { 999, "999" }, { 1000, "1K" }, { 1530, "1.5K" }, { 999960, "1M" }, { 2.5e9, "2.5B" }, { 123456, "123K" } } do
	check("format " .. pair[1], Logic.format(pair[1]) == pair[2])
end
check("clock", Logic.clock(65) == "1:05" and Logic.clock(3700) == "1h 01m" and Logic.clock(90000) == "1d 1h")

-- texts: both languages exist and use the same placeholders
for key, entry in Strings.all do
	check("two languages " .. key, #entry == 2)
	for n = 1, 3 do
		check("placeholders " .. key, (string.find(entry[1], "{" .. n .. "}", 1, true) == nil) == (string.find(entry[2], "{" .. n .. "}", 1, true) == nil))
	end
end
for _, group in Config.Quests do
	for _, quest in group do
		check("quest text", Strings.all["q_" .. quest.kind] ~= nil)
	end
end

-- Escape: run the straight chase for every zone and find the slowest walk speed that gets away -----------
local function escapes(zone: number, spot: any, walk: number): boolean
	local k = Config.Zone
	local px, pz = spot.X, spot.Y
	local gx, gz = k.guardHome.X, k.guardHome.Y
	local v, g, t, dt = walk * Config.CarryFactor, Config.Zones[zone].guard, 0, 1 / 30
	while px > 0 do
		-- the player runs to the nearest point of the gate, away from the walls
		local goalZ = math.clamp(pz, -(k.gateHalf - 4), k.gateHalf - 4)
		local dx, dz = -px - 1, goalZ - pz
		local len = math.sqrt(dx * dx + dz * dz)
		px += dx / len * v * dt
		pz += dz / len * v * dt
		if t > k.wakeDelay then
			local ex, ez = px - gx, pz - gz
			local e = math.sqrt(ex * ex + ez * ez)
			if e < k.catchRadius + g * dt then
				return false
			end
			gx += ex / e * g * dt
			gz += ez / e * g * dt
		end
		t += dt
	end
	return true
end
for zone, def in Config.Zones do
	local easiest, hardest = 999, 0
	for _, spot in Config.Zone.spots do
		local walk = 10
		while not escapes(zone, spot, walk) do
			walk += 0.5
		end
		easiest = math.min(easiest, walk)
		hardest = math.max(hardest, walk)
	end
	print(string.format("zone %d  guard %d  sign %d  -> first spot %.1f, all spots %.1f", zone, def.guard, def.need, easiest, hardest))
	check("sign tells the truth " .. zone, def.need >= hardest)
	check("sign is not far off " .. zone, def.need <= hardest + 4 or zone == 1)
	check("reachable " .. zone, hardest <= Config.MaxWalk)
end

print(passed .. " checks passed")
