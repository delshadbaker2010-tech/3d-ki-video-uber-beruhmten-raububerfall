-- How fast does a diligent player get on?  lune run tests/pace
local M = require("./load")
local Config = M.load("src/shared/Config.luau")
local Logic = M.load("src/shared/Logic.luau")
math.randomseed(4)
local d = Logic.newData()
local t, zone, seen, tier = 0, 1, {}, 1
local function spend(seconds: number)
	local sum = 0
	for _, g in d.goofs do
		sum += Logic.goofIncome(g)
	end
	d.coins += sum * Logic.multiplier(d, false) * seconds
	t += seconds
end
local function say(text: string)
	print(string.format("%6.1f min  %s", t / 60, text))
end
while t < 20 * 3600 do
	-- buy the cheapest upgrade as long as it costs less than half of the coins
	for _ = 1, 5 do
		local best, cost
		for _, kind in Config.UpgradeOrder do
			local c = Logic.upgradeCost(kind, d.up[kind])
			if kind ~= "shield" and c and (not cost or c < cost) then
				best, cost = kind, c
			end
		end
		if best and d.coins > cost * 2 then
			d.coins -= cost
			d.up[best] += 1
		end
	end
	if d.coins >= Logic.rebirthCost(d.rebirths) then
		d.rebirths += 1
		d.coins, d.speed = 0, 0
		d.up.train, d.up.luck, d.up.shield = 0, 0, 0
		d.glory += 100 * d.rebirths
		say("rebirth " .. d.rebirths)
	end
	local walk = Logic.walkSpeed(d.speed)
	zone = 1
	for z, def in Config.Zones do
		if walk >= def.need then
			zone = z
		end
	end
	if not seen[zone] then
		seen[zone] = true
		say("zone " .. zone)
	end
	-- a third of the time on the treadmill
	d.speed += Logic.trainGain(d) * 30
	spend(30)
	local distance = Config.Zone.firstZ + (zone - 1) // 2 * Config.Zone.stepZ + 200
	spend(distance * 2 / walk + 6)
	local goof = { id = Logic.rollGoof(zone, math.random()), m = Logic.rollMutation(Logic.luck(d), math.random(), false) }
	d.glory += Logic.depositGlory(goof)
	table.insert(d.goofs, goof)
	table.sort(d.goofs, function(a, b)
		return Logic.goofIncome(a) > Logic.goofIncome(b)
	end)
	while #d.goofs > Logic.slots(d) do
		d.coins += Logic.sellPrice(table.remove(d.goofs) :: any)
	end
	local now = Logic.rankInfo(Logic.rankLevel(d.glory))
	if now ~= tier then
		tier = now
		say("rank " .. Config.RankTiers[tier].key)
	end
end
say("glory " .. d.glory .. ", rebirths " .. d.rebirths)
