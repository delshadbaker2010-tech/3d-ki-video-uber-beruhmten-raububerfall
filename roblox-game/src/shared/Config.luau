--!strict
-- All numbers of the game in one place. Change balance here, nowhere else.
local C3 = Color3.fromRGB

local Config = {}

Config.GameName = "STEAL A GOOF"
Config.MaxPlayers = 8 -- must match the server size on the Creator Hub (there are 8 bases)
Config.DataVersion = "v1" -- a new name here resets everybody's progress

-- Rarity ---------------------------------------------------------------------
Config.Tiers = {
	{ key = "common", color = C3(150, 220, 120), weight = 60, income = 1, glory = 2 },
	{ key = "rare", color = C3(70, 170, 255), weight = 28, income = 3, glory = 4 },
	{ key = "epic", color = C3(190, 90, 255), weight = 10, income = 10, glory = 10 },
	{ key = "legendary", color = C3(255, 190, 40), weight = 2, income = 40, glory = 30 },
}

-- Rolled when a goof is picked up. chance is the base chance at luck 1.
Config.Mutations = {
	none = { mult = 1, chance = 0, label = "", color = C3(255, 255, 255) },
	gold = { mult = 2, chance = 0.08, label = "GOLD", color = C3(255, 205, 50) },
	neon = { mult = 4, chance = 0.02, label = "NEON", color = C3(60, 255, 230) },
	rainbow = { mult = 10, chance = 0.004, label = "RAINBOW", color = C3(255, 90, 200) },
}
Config.MutationOrder = { "rainbow", "neon", "gold" } -- best first

-- Goofs: four per zone, from common to legendary -------------------------------
export type GoofDef = {
	name: string,
	zone: number,
	tier: number,
	shape: string,
	color: Color3,
	color2: Color3,
	extra: string,
}
local function g(name: string, zone: number, tier: number, shape: string, color: Color3, color2: Color3, extra: string): GoofDef
	return { name = name, zone = zone, tier = tier, shape = shape, color = color, color2 = color2, extra = extra }
end
Config.Goofs = {
	g("Toasty Tim", 1, 1, "block", C3(226, 170, 98), C3(150, 90, 40), "butter"),
	g("Muffin Mo", 1, 2, "ball", C3(255, 140, 190), C3(255, 240, 250), "cherry"),
	g("Baron Baguette", 1, 3, "tall", C3(214, 150, 70), C3(40, 40, 50), "tophat"),
	g("Queen Cupcake", 1, 4, "ball", C3(255, 110, 200), C3(255, 215, 60), "crown"),

	g("Coco Nutty", 2, 1, "ball", C3(140, 90, 50), C3(70, 200, 90), "leaf"),
	g("Captain Crabby", 2, 2, "wide", C3(255, 85, 60), C3(255, 180, 90), "claws"),
	g("Octo Otto", 2, 3, "ball", C3(150, 90, 230), C3(235, 160, 255), "tentacles"),
	g("Admiral Shark", 2, 4, "tall", C3(90, 150, 200), C3(240, 245, 255), "fin"),

	g("Sandy Block", 3, 1, "block", C3(240, 205, 120), C3(200, 150, 70), "bow"),
	g("Cactus Carl", 3, 2, "tall", C3(80, 190, 90), C3(255, 110, 170), "arms"),
	g("Mummy Max", 3, 3, "tall", C3(240, 235, 215), C3(120, 220, 210), "bands"),
	g("Pharaoh Fluff", 3, 4, "block", C3(255, 200, 50), C3(40, 90, 220), "nemes"),

	g("Ice Cubert", 4, 1, "block", C3(150, 225, 255), C3(255, 255, 255), "earmuffs"),
	g("Penguin Pete", 4, 2, "ball", C3(45, 55, 85), C3(255, 165, 40), "beak"),
	g("Yeti Betty", 4, 3, "wide", C3(235, 245, 255), C3(110, 160, 255), "horns"),
	g("Frost Dragon", 4, 4, "block", C3(90, 170, 255), C3(220, 250, 255), "wings"),

	g("Lava Larry", 5, 1, "ball", C3(255, 90, 40), C3(255, 210, 60), "flame"),
	g("Rocky Ron", 5, 2, "wide", C3(95, 85, 90), C3(255, 120, 40), "spikes"),
	g("Devil Dave", 5, 3, "tall", C3(220, 40, 50), C3(50, 20, 30), "horns"),
	g("Phoenix Phil", 5, 4, "ball", C3(255, 140, 30), C3(255, 235, 90), "wings"),

	g("Bleep Bloop", 6, 1, "ball", C3(120, 255, 130), C3(200, 120, 255), "antenna"),
	g("Robo Rob", 6, 2, "block", C3(180, 195, 215), C3(255, 80, 90), "antenna"),
	g("Saturn Sam", 6, 3, "ball", C3(255, 180, 110), C3(150, 120, 255), "ring"),
	g("Cosmo King", 6, 4, "ball", C3(70, 40, 160), C3(255, 220, 80), "crown"),
} :: { GoofDef }

-- Zones ------------------------------------------------------------------------
-- guard = guard speed in studs per second, need = walk speed that is safe for every goof (checked by tests/logic)
Config.Zones = {
	{ key = "bakery", guardName = "Chef Grumpf", guard = 16, need = 20, income = 1, color = C3(255, 175, 215), accent = C3(255, 100, 160) },
	{ key = "pirate", guardName = "Kraken Karl", guard = 26, need = 30, income = 8, color = C3(250, 222, 150), accent = C3(40, 180, 220) },
	{ key = "pyramid", guardName = "Sphinx Stinky", guard = 38, need = 42, income = 60, color = C3(245, 200, 110), accent = C3(225, 120, 40) },
	{ key = "ice", guardName = "Snow Goliath", guard = 50, need = 54, income = 450, color = C3(200, 240, 255), accent = C3(80, 160, 255) },
	{ key = "volcano", guardName = "Magma Mike", guard = 68, need = 68, income = 3500, color = C3(100, 70, 75), accent = C3(255, 95, 35) },
	{ key = "space", guardName = "Alien Boss", guard = 88, need = 80, income = 28000, color = C3(75, 60, 130), accent = C3(120, 255, 160) },
}
Config.Zone = {
	half = 65, -- zones are 130 x 130 studs
	roadHalf = 14,
	firstZ = 235,
	stepZ = 150,
	gateHalf = 22,
	guardHome = Vector2.new(85, 0), -- distance from the road, sideways offset
	spots = {
		Vector2.new(70, -48), Vector2.new(70, 48),
		Vector2.new(95, -48), Vector2.new(95, 48),
		Vector2.new(118, -26), Vector2.new(118, 26),
	},
	wakeDelay = 0.7,
	catchRadius = 5,
	respawn = 7,
	refresh = 50, -- untouched goofs are swapped after this many seconds
}

-- Movement ----------------------------------------------------------------------
Config.BaseWalk = 20
Config.MaxWalk = 90
Config.CarryFactor = 0.9
Config.TrainPerSecond = 0.5

-- Upgrades (bought with coins) ------------------------------------------------------
Config.UpgradeOrder = { "train", "luck", "slots", "shield" }
Config.Upgrades = {
	train = { icon = "🏋️", base = 50, growth = 1.6, max = 40, color = C3(255, 130, 60) },
	luck = { icon = "🍀", base = 500, growth = 2.4, max = 20, color = C3(80, 210, 100) },
	slots = { icon = "🏠", base = 300, growth = 3, max = 12, color = C3(80, 160, 255) },
	shield = { icon = "🛡️", base = 200, growth = 2, max = 10, color = C3(170, 110, 255) },
}
Config.BaseSlots = 8
Config.MaxSlots = 20
Config.LuckPerLevel = 0.08

-- Shield and stealing between players ------------------------------------------------
Config.ShieldTime = 45
Config.ShieldPerLevel = 6
Config.ShieldCooldown = 40 -- open time after the shield ends
Config.PvpRank = 3 -- below this rank level nobody can rob you and you cannot rob
Config.MaxRobbed = 3 -- at most this many losses ...
Config.RobbedWindow = 600 -- ... per this many seconds
Config.InsuranceSeconds = 300 -- a robbed player gets this much income of the goof as coins
Config.GloryPerVictimPerDay = 3 -- stops friends from farming each other
Config.StealGlory = 15
Config.DefendGlory = 8
Config.SlapRange = 11
Config.SlapCooldown = 0.9

-- Glory and ranks -----------------------------------------------------------------
Config.RankTiers = {
	{ key = "rookie", icon = "🥚", color = C3(170, 180, 190) },
	{ key = "bronze", icon = "🥉", color = C3(215, 135, 75) },
	{ key = "silver", icon = "🥈", color = C3(205, 220, 235) },
	{ key = "gold", icon = "🥇", color = C3(255, 205, 50) },
	{ key = "platinum", icon = "💠", color = C3(110, 235, 215) },
	{ key = "diamond", icon = "💎", color = C3(90, 180, 255) },
	{ key = "master", icon = "🔮", color = C3(185, 100, 255) },
	{ key = "grandmaster", icon = "🔥", color = C3(255, 85, 85) },
	{ key = "legend", icon = "⚡", color = C3(255, 240, 90) },
	{ key = "mythic", icon = "🌈", color = C3(255, 105, 215) },
}
Config.CatchUpPerPlace = 0.05 -- everybody behind the leader earns 5% more glory per place
Config.CatchUpMax = 0.35
Config.KingIncome = 0.15 -- the server's number 1 earns 15% more coins

-- Rebirth ------------------------------------------------------------------------
Config.RebirthBase = 5e5
Config.RebirthGrowth = 14
Config.RebirthIncome = 0.5
Config.RebirthTrain = 0.25

Config.OfflineCap = 2 * 3600 -- income while away, in seconds
Config.OfflineFactor = 0.5

-- Weekly world ranking rewards (gems) by final place --------------------------------
Config.WeekRewards = {
	{ upTo = 1, gems = 1000 },
	{ upTo = 2, gems = 600 },
	{ upTo = 3, gems = 400 },
	{ upTo = 10, gems = 200 },
	{ upTo = 100, gems = 75 },
}

-- Daily quests: one is drawn from each group -----------------------------------------
Config.Quests = {
	{ -- easy
		{ kind = "deposit", goal = 5 },
		{ kind = "train", goal = 90 },
		{ kind = "collect", goal = 5 },
	},
	{ -- medium
		{ kind = "rare", goal = 4 },
		{ kind = "deposit", goal = 15 },
		{ kind = "upgrade", goal = 5 },
	},
	{ -- hard
		{ kind = "epic", goal = 3 },
		{ kind = "steal", goal = 2, pvp = true },
		{ kind = "meteor", goal = 1, pvp = true },
		{ kind = "mutant", goal = 4 },
	},
}
Config.QuestRewards = {
	{ gems = 10, glory = 15 },
	{ gems = 20, glory = 35 },
	{ gems = 35, glory = 70 },
}
Config.QuestBonus = { gems = 30, goldRuns = 2 }
Config.LoginGems = { 5, 10, 15, 20, 25, 30, 60 }

-- Server events ------------------------------------------------------------------
Config.EventFirst = 120
Config.EventGap = 200
Config.EventTime = 75
Config.Events = {
	{ key = "goldrush", icon = "✨", color = C3(255, 205, 50) },
	{ key = "doubleglory", icon = "🏆", color = C3(255, 120, 60) },
	{ key = "sleepy", icon = "💤", color = C3(120, 160, 255) },
	{ key = "meteor", icon = "☄️", color = C3(255, 80, 120) },
}

-- Trails (bought with gems; the price is fixed, nothing is random) -----------------------
Config.Trails = {
	{ key = "mint", price = 25, a = C3(120, 255, 200), b = C3(60, 200, 255) },
	{ key = "bubblegum", price = 50, a = C3(255, 130, 200), b = C3(255, 220, 240) },
	{ key = "lemon", price = 80, a = C3(255, 245, 90), b = C3(140, 255, 90) },
	{ key = "ocean", price = 130, a = C3(40, 120, 255), b = C3(60, 255, 230) },
	{ key = "lava", price = 220, a = C3(255, 60, 30), b = C3(255, 210, 60) },
	{ key = "galaxy", price = 400, a = C3(130, 60, 255), b = C3(255, 90, 210) },
	{ key = "shadow", price = 700, a = C3(20, 20, 30), b = C3(150, 60, 255) },
	{ key = "royal", price = 1200, a = C3(255, 200, 40), b = C3(255, 255, 255) },
}

-- Codes: write them in capitals ------------------------------------------------------
Config.Codes = {
	RELEASE = { gems = 50, goldRuns = 1 },
	GOOFY = { gems = 25, goldRuns = 0 },
	NUMBER1 = { gems = 30, goldRuns = 1 },
} :: { [string]: { gems: number, goldRuns: number } }

-- Sounds --------------------------------------------------------------------------
-- rbxasset = part of every Roblox client, the numbers come from Roblox' own documentation.
Config.Music = { "rbxassetid://1841461968", "rbxassetid://1846248593" }

Config.BaseColors = {
	C3(255, 90, 90), C3(255, 165, 60), C3(255, 220, 70), C3(100, 220, 100),
	C3(70, 210, 220), C3(80, 140, 255), C3(170, 100, 255), C3(255, 110, 200),
}

return Config
