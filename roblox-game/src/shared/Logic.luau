--!strict
-- Pure rules without any Roblox services, so that they can be tested outside of Studio.
local Config = require(script.Parent.Config)

local Logic = {}

export type Goof = { id: number, m: string }
export type Quest = { kind: string, goal: number, have: number, claimed: boolean }

-- Time ---------------------------------------------------------------------------
function Logic.dayId(t: number): number
	return math.floor(t / 86400)
end

-- Weeks start on Monday, 00:00 UTC (1 January 1970 was a Thursday).
function Logic.weekId(t: number): number
	return math.floor((t / 86400 + 3) / 7)
end

function Logic.weekEnds(t: number): number
	return ((Logic.weekId(t) + 1) * 7 - 3) * 86400
end

-- Player data ----------------------------------------------------------------------
function Logic.newData(): any
	return {
		coins = 0,
		pending = 0,
		gems = 0,
		speed = 0,
		up = { train = 0, luck = 0, slots = 0, shield = 0 },
		rebirths = 0,
		glory = 0,
		rank = 1, -- last rank level that was celebrated
		week = { id = 0, glory = 0 },
		rewardedWeek = 0,
		champion = 0, -- place in the last weekly world ranking (0 = none)
		goofs = {},
		index = {},
		daily = { id = 0, quests = {}, bonus = false, victims = {} },
		login = { day = 0, streak = 0 },
		trails = {},
		trail = "",
		codes = {},
		goldRuns = 0,
		lastSeen = 0,
		stats = { deposits = 0, steals = 0, collects = 0 },
	}
end

-- Adds fields that are missing in older saves.
function Logic.reconcile(data: any, template: any): any
	for key, value in template do
		if data[key] == nil then
			if type(value) == "table" then
				data[key] = Logic.reconcile({}, value)
			else
				data[key] = value
			end
		elseif type(value) == "table" and type(data[key]) == "table" then
			Logic.reconcile(data[key], value)
		end
	end
	return data
end

-- Speed ----------------------------------------------------------------------------
function Logic.walkSpeed(speed: number): number
	return math.min(Config.MaxWalk, Config.BaseWalk + 2.2 * math.max(0, speed) ^ 0.4)
end

function Logic.trainGain(data: any): number
	return Config.TrainPerSecond * (1 + 0.15 * data.up.train) * (1 + Config.RebirthTrain * data.rebirths)
end

-- Income ---------------------------------------------------------------------------
function Logic.goofIncome(goof: Goof): number
	local def = Config.Goofs[goof.id]
	return Config.Zones[def.zone].income * Config.Tiers[def.tier].income * (Config.Mutations :: any)[goof.m].mult
end

function Logic.multiplier(data: any, isKing: boolean): number
	return (1 + Config.RebirthIncome * data.rebirths) * (if isKing then 1 + Config.KingIncome else 1)
end

function Logic.sellPrice(goof: Goof): number
	return Logic.goofIncome(goof) * 30
end

function Logic.offline(data: any, now: number): number
	if data.lastSeen <= 0 then
		return 0
	end
	local seconds = math.clamp(now - data.lastSeen, 0, Config.OfflineCap)
	if seconds < 60 then
		return 0
	end
	local sum = 0
	for _, goof in data.goofs do
		sum += Logic.goofIncome(goof)
	end
	return math.floor(sum * Logic.multiplier(data, false) * seconds * Config.OfflineFactor)
end

-- Upgrades ---------------------------------------------------------------------------
function Logic.upgradeCost(kind: string, level: number): number?
	local up = (Config.Upgrades :: any)[kind]
	if not up or level >= up.max then
		return nil
	end
	return math.floor(up.base * up.growth ^ level)
end

function Logic.slots(data: any): number
	return math.min(Config.MaxSlots, Config.BaseSlots + data.up.slots)
end

function Logic.luck(data: any): number
	return 1 + Config.LuckPerLevel * data.up.luck
end

function Logic.shieldTime(data: any): number
	return Config.ShieldTime + Config.ShieldPerLevel * data.up.shield
end

function Logic.rebirthCost(rebirths: number): number
	return Config.RebirthBase * Config.RebirthGrowth ^ rebirths
end

-- Rolling ----------------------------------------------------------------------------
function Logic.rollGoof(zone: number, roll: number, minTier: number?): number
	local low = minTier or 1
	local total = 0
	for tier = low, #Config.Tiers do
		total += Config.Tiers[tier].weight
	end
	local x = roll * total
	local pick = low
	for tier = low, #Config.Tiers do
		pick = tier
		x -= Config.Tiers[tier].weight
		if x < 0 then
			break
		end
	end
	return (zone - 1) * 4 + pick
end

function Logic.rollMutation(luck: number, roll: number, atLeastGold: boolean): string
	local x = roll
	for _, key in Config.MutationOrder do
		x -= (Config.Mutations :: any)[key].chance * luck
		if x < 0 then
			return key
		end
	end
	return if atLeastGold then "gold" else "none"
end

-- Glory and ranks ----------------------------------------------------------------------
function Logic.depositGlory(goof: Goof): number
	local def = Config.Goofs[goof.id]
	local bonus = if goof.m == "none" then 1 elseif goof.m == "gold" then 1.5 elseif goof.m == "neon" then 2 else 4
	return math.floor(def.zone ^ 1.5 * Config.Tiers[def.tier].glory * bonus + 0.5)
end

function Logic.rankThreshold(level: number): number
	if level <= 1 then
		return 0
	end
	return math.floor(15 * (level - 1) ^ 2.6 / 5 + 0.5) * 5
end

function Logic.rankLevel(glory: number): number
	local level = 1
	while glory >= Logic.rankThreshold(level + 1) do
		level += 1
	end
	return level
end

-- Ten tiers with three steps each. After the last one the climb goes on with stars.
function Logic.rankInfo(level: number): (number, string)
	local tiers = #Config.RankTiers
	if level > tiers * 3 then
		return tiers, "★" .. (level - tiers * 3)
	end
	local tier = math.floor((level - 1) / 3) + 1
	return tier, ({ "I", "II", "III" })[(level - 1) % 3 + 1]
end

function Logic.rankReward(level: number): { gems: number, goldRuns: number, newTier: boolean }
	local newTier = level <= #Config.RankTiers * 3 and (level - 1) % 3 == 0
	return {
		gems = 5 + level * (if newTier then 5 else 1),
		goldRuns = if newTier then 1 else 0,
		newTier = newTier,
	}
end

-- entries: { { id, glory, since } } -> sorted, best first. On a tie the earlier one stays ahead.
function Logic.standings(entries: { any }): { any }
	local list = table.clone(entries)
	table.sort(list, function(a: any, b: any)
		if a.glory ~= b.glory then
			return a.glory > b.glory
		end
		if a.since ~= b.since then
			return a.since < b.since
		end
		return a.id < b.id
	end)
	return list
end

function Logic.catchUp(place: number): number
	return 1 + math.min(Config.CatchUpMax, Config.CatchUpPerPlace * math.max(0, place - 1))
end

function Logic.weekGems(place: number): number
	for _, row in Config.WeekRewards do
		if place >= 1 and place <= row.upTo then
			return row.gems
		end
	end
	return 0
end

-- Days -----------------------------------------------------------------------------------
function Logic.rollQuests(random: (n: number) -> number, canPvp: boolean): { Quest }
	local out: { Quest } = {}
	local used: { [string]: boolean } = {}
	for _, group in Config.Quests do
		local pool: { any } = {}
		for _, quest in group :: { any } do
			if not used[quest.kind] and (canPvp or not quest.pvp) then
				table.insert(pool, quest)
			end
		end
		local pick = pool[random(#pool)]
		used[pick.kind] = true
		table.insert(out, { kind = pick.kind, goal = pick.goal, have = 0, claimed = false })
	end
	return out
end

-- Returns true when a new day has started for this player.
function Logic.newDay(data: any, now: number, random: (n: number) -> number): boolean
	local day = Logic.dayId(now)
	if data.daily.id == day then
		return false
	end
	local canPvp = Logic.rankLevel(data.glory) >= Config.PvpRank
	data.daily = { id = day, quests = Logic.rollQuests(random, canPvp), bonus = false, victims = {} }
	return true
end

-- Login reward. A missed day costs one step only, the streak never falls back to zero.
function Logic.login(data: any, now: number): number?
	local day = Logic.dayId(now)
	local missed = day - data.login.day - 1
	if data.login.day >= day then
		return nil
	end
	if data.login.day == 0 or missed <= 0 then
		data.login.streak += 1
	else
		data.login.streak = math.max(1, data.login.streak - math.min(missed, 2) + 1)
	end
	data.login.day = day
	return Config.LoginGems[(data.login.streak - 1) % #Config.LoginGems + 1]
end

function Logic.progress(data: any, kind: string, amount: number): { Quest }
	local finished = {}
	for _, quest in data.daily.quests do
		if quest.kind == kind and quest.have < quest.goal then
			quest.have = math.min(quest.goal, quest.have + amount)
			if quest.have >= quest.goal then
				table.insert(finished, quest)
			end
		end
	end
	return finished
end

function Logic.newWeek(data: any, now: number): boolean
	local week = Logic.weekId(now)
	if data.week.id == week then
		return false
	end
	data.week = { id = week, glory = 0 }
	return true
end

-- Numbers -------------------------------------------------------------------------------
local SUFFIX = { "", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc" }
function Logic.format(n: number): string
	if n < 1000 then
		return tostring(math.floor(n + 1e-6))
	end
	local i = 1
	while n >= 999.95 and i < #SUFFIX do
		n /= 1000
		i += 1
	end
	if n >= 1e6 then
		return string.format("%.1e", n) .. SUFFIX[i]
	end
	local text = if n >= 100 then string.format("%.0f", n) else string.format("%.1f", n)
	return (string.gsub(text, "%.0$", "")) .. SUFFIX[i]
end

function Logic.clock(seconds: number): string
	local s = math.max(0, math.floor(seconds))
	if s >= 86400 then
		return string.format("%dd %dh", s // 86400, s % 86400 // 3600)
	elseif s >= 3600 then
		return string.format("%dh %02dm", s // 3600, s % 3600 // 60)
	end
	return string.format("%d:%02d", s // 60, s % 60)
end

return Logic
