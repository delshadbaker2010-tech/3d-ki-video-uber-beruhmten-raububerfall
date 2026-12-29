--!strict
-- The game itself. The server decides everything, clients only send wishes.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local CollectionService = game:GetService("CollectionService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Logic = require(Shared.Logic)
local Builder = require(Shared.GoofBuilder)
local World = require(script.Parent.World)
local Data = require(script.Parent.Data)
local Boards = require(script.Parent.Leaderboards)

type Goof = Logic.Goof
type Carry = {
	kind: string, -- "zone", "base" or "meteor"
	goof: Goof,
	victim: Player?,
	model: Model,
	at: number,
	from: Vector3,
}
type Session = {
	player: Player,
	data: any,
	base: World.Base,
	carry: Carry?,
	stolen: { [Goof]: boolean }, -- own goofs that somebody is carrying away right now
	models: { [Goof]: Model },
	robbed: { number },
	revenge: { [number]: boolean },
	shieldUntil: number,
	shieldReady: number,
	training: boolean,
	trainSum: number,
	since: number, -- when the current glory was reached (decides ties)
	dirty: boolean,
	lastSlap: number,
	lastCollect: number,
	calls: number,
	place: number,
	noCatchUntil: number,
	tag: { gui: BillboardGui, place: TextLabel, rank: TextLabel }?,
}

local sessions: { [Player]: Session } = {}
local rng = Random.new()
local function rint(n: number): number
	return rng:NextInteger(1, n)
end

-- Remotes ------------------------------------------------------------------------------
local remotes = Instance.new("Folder")
remotes.Name = "Remotes"
local function remote(class: string, name: string): any
	local r = Instance.new(class)
	r.Name = name
	r.Parent = remotes
	return r
end
local StateEvent: RemoteEvent = remote("RemoteEvent", "State")
local NotifyEvent: RemoteEvent = remote("RemoteEvent", "Notify")
local ActionEvent: RemoteEvent = remote("RemoteEvent", "Action")

World.build()
remotes.Parent = ReplicatedStorage

local function tell(player: Player, kind: string, key: string, ...: any)
	NotifyEvent:FireClient(player, kind, key, ...)
end
local function tellAll(kind: string, key: string, ...: any)
	NotifyEvent:FireAllClients(kind, key, ...)
end

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if character and humanoid and humanoid.Health > 0 then
		return character:FindFirstChild("HumanoidRootPart") :: BasePart?
	end
	return nil
end

-- Event of the moment ---------------------------------------------------------------------
local event = { key = "", ends = 0, nextAt = os.clock() + Config.EventFirst }
local king: Player? = nil
-- Events come from a shuffled bag: every event happens before one repeats.
local bag: { string } = {}
local function nextEvent(): string
	if #bag == 0 then
		for _, def in Config.Events do
			table.insert(bag, rint(#bag + 1), def.key)
		end
	end
	return table.remove(bag) :: string
end

-- State for the client -----------------------------------------------------------------------
local function incomeOf(s: Session): number
	local sum = 0
	for _, goof in s.data.goofs do
		if not s.stolen[goof] then
			sum += Logic.goofIncome(goof)
		end
	end
	return sum * Logic.multiplier(s.data, s.player == king)
end

local function standings(): { any }
	local list = {}
	for player, s in sessions do
		table.insert(list, { id = player.UserId, glory = s.data.week.glory, since = s.since, s = s })
	end
	return Logic.standings(list)
end

local function sendState(s: Session)
	s.dirty = false
	local d = s.data
	local list = standings()
	local ahead = if s.place > 1 then list[s.place - 1] else nil
	local behind = list[s.place + 1]
	local board = {}
	for i, entry in list do
		board[i] = { name = entry.s.player.DisplayName, glory = entry.glory, me = entry.s == s }
	end
	StateEvent:FireClient(s.player, {
		coins = d.coins, gems = d.gems, speed = d.speed, glory = d.glory, week = d.week.glory,
		up = d.up, rebirths = d.rebirths, index = d.index, daily = { quests = d.daily.quests, bonus = d.daily.bonus },
		login = d.login, trails = d.trails, trail = d.trail, goldRuns = d.goldRuns, goofs = #d.goofs,
		stats = d.stats, champion = d.champion,
		income = incomeOf(s), place = s.place, count = #list, board = board,
		ahead = if ahead then { name = ahead.s.player.DisplayName, gap = ahead.glory - d.week.glory } else nil,
		behind = if behind then { name = behind.s.player.DisplayName, gap = d.week.glory - behind.glory } else nil,
		carrying = s.carry ~= nil,
		base = s.base.index,
		saving = not Data.offline,
		event = if event.key ~= "" then { key = event.key, left = event.ends - os.clock() } else nil,
		worldWeek = Boards.week, worldAll = Boards.all,
	})
end

-- Rewards -------------------------------------------------------------------------------------
local function setSpeed(s: Session)
	local character = s.player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.WalkSpeed = Logic.walkSpeed(s.data.speed) * (if s.carry then Config.CarryFactor else 1)
	end
end

local function quest(s: Session, kind: string, amount: number)
	for _, q in Logic.progress(s.data, kind, amount) do
		tell(s.player, "quest", "questDone", q.kind)
	end
	s.dirty = true
end

local function updateTag(s: Session)
	local tag = s.tag
	if not tag then
		return
	end
	local level = Logic.rankLevel(s.data.glory)
	local tier, step = Logic.rankInfo(level)
	local def = Config.RankTiers[tier]
	tag.rank.Text = def.icon .. " " .. string.upper(def.key) .. " " .. step
	tag.rank.TextColor3 = def.color
	tag.place.Text = (if s.place == 1 then "👑 #1  " else "#" .. s.place .. "  ") .. s.player.DisplayName
	tag.place.TextColor3 = if s.place == 1 then Color3.fromRGB(255, 215, 60) else Color3.new(1, 1, 1)
end

local function crown(player: Player, on: boolean)
	local character = player.Character
	if not character then
		return
	end
	local old = character:FindFirstChild("KingCrown")
	if old then
		old:Destroy()
	end
	local head = character:FindFirstChild("Head")
	if not on or not head or not head:IsA("BasePart") then
		return
	end
	local model = Instance.new("Model")
	model.Name = "KingCrown"
	local function piece(size: Vector3, offset: CFrame, color: Color3)
		local p = Instance.new("Part")
		p.Size = size
		p.Color = color
		p.Material = Enum.Material.Foil
		p.CanCollide = false
		p.CanTouch = false
		p.CanQuery = false
		p.Massless = true
		p.CFrame = head.CFrame * offset
		local w = Instance.new("WeldConstraint")
		w.Part0 = head
		w.Part1 = p
		w.Parent = p
		p.Parent = model
	end
	local y = head.Size.Y / 2 + 0.35
	for i = 0, 7 do
		local ring = CFrame.new(0, y, 0) * CFrame.Angles(0, i / 8 * math.pi * 2, 0)
		piece(Vector3.new(0.65, 0.45, 0.15), ring * CFrame.new(0, 0, -0.75), Color3.fromRGB(255, 200, 40))
		if i % 2 == 0 then
			piece(Vector3.new(0.3, 0.75, 0.15), ring * CFrame.new(0, 0.4, -0.75), Color3.fromRGB(255, 200, 40))
			piece(Vector3.new(0.25, 0.25, 0.25), ring * CFrame.new(0, 0.85, -0.75), Color3.fromRGB(255, 60, 100))
		end
	end
	model.Parent = character
end

-- Sorts the server ranking and celebrates everybody who moved up.
local function updateRanking(announce: boolean)
	local list = standings()
	for i, entry in list do
		local s: Session = entry.s
		local old = s.place
		s.place = i
		if old ~= i then
			s.dirty = true
			if announce and old > 0 and i < old and entry.glory > 0 then
				tell(s.player, "place", "placeUp", i)
				local passed = list[i + 1]
				if passed then
					tell(passed.s.player, "warn", "overtaken", s.player.DisplayName)
				end
			end
		end
		updateTag(s)
		local stats = s.player:FindFirstChild("leaderstats")
		if stats then
			(stats:FindFirstChild("🏆 Week") :: IntValue).Value = s.data.week.glory;
			(stats:FindFirstChild("Rank") :: StringValue).Value = "#" .. i
		end
	end
	local first = list[1]
	local newKing = if first and first.glory > 0 then first.s.player else nil
	if newKing ~= king then
		if king and king.Parent then
			crown(king, false)
		end
		local had = king
		king = newKing
		if newKing then
			crown(newKing, true)
			if announce or not had then
				tellAll("king", "newKing", newKing.DisplayName)
			end
		end
	end
end

local function giveGlory(s: Session, amount: number, catchUp: boolean): number
	local d = s.data
	local n = amount
	if event.key == "doubleglory" then
		n *= 2
	end
	if catchUp then
		n *= Logic.catchUp(s.place)
	end
	n = math.floor(n + 0.5)
	Logic.newWeek(d, os.time())
	d.glory += n
	d.week.glory += n
	s.since = os.clock()
	local level = Logic.rankLevel(d.glory)
	if level > d.rank then
		local gems, golds, newTier = 0, 0, false
		for l = d.rank + 1, level do
			local reward = Logic.rankReward(l)
			gems += reward.gems
			golds += reward.goldRuns
			newTier = newTier or reward.newTier
		end
		d.rank = level
		d.gems += gems
		d.goldRuns += golds
		tell(s.player, "rankup", "rankup", level, gems, golds)
		if newTier then
			local tier = Logic.rankInfo(level)
			for player in sessions do
				if player ~= s.player then
					tell(player, "info", "otherRank", s.player.DisplayName, Config.RankTiers[tier].key)
				end
			end
		end
	end
	s.dirty = true
	updateRanking(true)
	return n
end

-- Goofs in the bases ----------------------------------------------------------------------------
local startBaseSteal: any = nil -- defined below

local function showBase(s: Session)
	local keep: { [Goof]: boolean } = {}
	for i, goof in s.data.goofs do
		keep[goof] = true
		local spot = s.base.slots[i] * CFrame.new(0, Builder.lift(goof.id), 0)
		local model = s.models[goof]
		if not model then
			model = Builder.build(goof.id, goof.m, spot, false)
			Builder.label(model, goof.id, goof.m)
			local prompt = Instance.new("ProximityPrompt")
			prompt.HoldDuration = 1.5
			prompt.MaxActivationDistance = 7
			prompt.RequiresLineOfSight = false
			prompt.ObjectText = Config.Goofs[goof.id].name
			prompt.ActionText = "Steal"
			prompt:SetAttribute("Owner", s.player.UserId)
			prompt:SetAttribute("Price", Logic.sellPrice(goof))
			prompt.Parent = model.PrimaryPart
			prompt.Triggered:Connect(function(who)
				local thief = sessions[who]
				if not thief or not table.find(s.data.goofs, goof) or s.stolen[goof] then
					return
				end
				if thief == s then
					table.remove(s.data.goofs, table.find(s.data.goofs, goof) :: number)
					local price = Logic.sellPrice(goof)
					s.data.coins += price
					tell(who, "coins", "sold", price)
					s.dirty = true
					showBase(s)
				else
					startBaseSteal(thief, s, goof)
				end
			end)
			model.Parent = s.base.folder
			CollectionService:AddTag(model, "Goof")
			s.models[goof] = model
			model:SetAttribute("Home", spot)
		elseif model:GetAttribute("Home") ~= spot then
			model:PivotTo(spot)
			model:SetAttribute("Home", spot)
		end
		-- a goof that is being carried away is hidden
		local hidden = s.stolen[goof] == true
		model.Parent = if hidden then nil else s.base.folder
	end
	for goof, model in s.models do
		if not keep[goof] then
			model:Destroy()
			s.models[goof] = nil
		end
	end
end

-- Carrying -----------------------------------------------------------------------------------------
local meteor: { goof: Goof, model: Model, position: Vector3 }? = nil
local dropMeteor: any = nil -- defined below

local function carryModel(player: Player, goof: Goof): Model
	local head = rootOf(player) :: BasePart
	local model = Builder.build(goof.id, goof.m, head.CFrame * CFrame.new(0, 3.2 + Builder.lift(goof.id), 0), true)
	Builder.label(model, goof.id, goof.m)
	local w = Instance.new("WeldConstraint")
	w.Part0 = head
	w.Part1 = model.PrimaryPart
	w.Parent = model.PrimaryPart
	model.Name = "Carried"
	model.Parent = player.Character
	return model
end

local function startCarry(s: Session, kind: string, goof: Goof, victim: Player?)
	local r = rootOf(s.player) :: BasePart
	s.carry = {
		kind = kind, goof = goof, victim = victim,
		model = carryModel(s.player, goof), at = os.clock(), from = r.Position,
	}
	s.dirty = true
	setSpeed(s)
end

-- Ends carrying without success. The goof goes back to where it belongs.
local function loseCarry(s: Session, key: string?, ...: any)
	local c = s.carry
	if not c then
		return
	end
	s.carry = nil
	c.model:Destroy()
	setSpeed(s)
	s.dirty = true
	if c.kind == "base" and c.victim then
		local owner = sessions[c.victim]
		if owner then
			owner.stolen[c.goof] = nil
			owner.dirty = true
			showBase(owner)
		end
	elseif c.kind == "meteor" then
		local r = rootOf(s.player)
		dropMeteor(c.goof, if r then r.Position else c.from)
	end
	if key then
		tell(s.player, "bad", key, ...)
	end
end

local function rollFor(s: Session, id: number): Goof
	local gold = event.key == "goldrush" or s.data.goldRuns > 0
	if event.key ~= "goldrush" and s.data.goldRuns > 0 then
		s.data.goldRuns -= 1
	end
	return { id = id, m = Logic.rollMutation(Logic.luck(s.data), rng:NextNumber(), gold) }
end

startBaseSteal = function(thief: Session, owner: Session, goof: Goof)
	local who = thief.player
	local now = os.clock()
	if thief.carry then
		return tell(who, "bad", "handsFull")
	elseif Logic.rankLevel(thief.data.glory) < Config.PvpRank then
		return tell(who, "bad", "needRank")
	elseif Logic.rankLevel(owner.data.glory) < Config.PvpRank then
		return tell(who, "bad", "protected")
	elseif owner.shieldUntil > now then
		return tell(who, "bad", "shielded")
	end
	local r = rootOf(who)
	local model = owner.models[goof]
	if not r or not model or (r.Position - model:GetPivot().Position).Magnitude > 16 then
		return
	end
	local recent = 0
	for _, t in owner.robbed do
		if now - t < Config.RobbedWindow then
			recent += 1
		end
	end
	for _ in owner.stolen do
		recent += 1
	end
	if recent >= Config.MaxRobbed then
		return tell(who, "bad", "robbedEnough")
	end
	owner.stolen[goof] = true
	owner.dirty = true
	showBase(owner)
	startCarry(thief, "base", goof, owner.player)
	tell(owner.player, "alarm", "alarm", who.DisplayName, Config.Goofs[goof.id].name)
	return
end

local function victimCount(s: Session, other: Player): boolean
	local key = tostring(other.UserId)
	local n = s.data.daily.victims[key] or 0
	s.data.daily.victims[key] = n + 1
	return n < Config.GloryPerVictimPerDay
end

-- Puts a goof into the base. A full base swaps out its weakest goof.
local function store(s: Session, goof: Goof): boolean
	local goofs = s.data.goofs
	if #goofs >= Logic.slots(s.data) then
		local worst, worstIncome = nil, Logic.goofIncome(goof)
		for i, g in goofs do
			local income = Logic.goofIncome(g)
			if income < worstIncome and not s.stolen[g] then
				worst, worstIncome = i, income
			end
		end
		if not worst then
			local price = Logic.sellPrice(goof)
			s.data.coins += price
			tell(s.player, "coins", "fullSold", price)
			return false
		end
		local price = Logic.sellPrice(goofs[worst])
		s.data.coins += price
		tell(s.player, "coins", "swapped", Config.Goofs[goofs[worst].id].name, price)
		goofs[worst] = goof
	else
		table.insert(goofs, goof)
	end
	showBase(s)
	return true
end

local function deposit(s: Session)
	local c = s.carry :: Carry
	local r = rootOf(s.player)
	if not r then
		return
	end
	-- Nobody can be home faster than their legs allow.
	local minimum = (r.Position - c.from).Magnitude / (Logic.walkSpeed(s.data.speed) * 1.5 + 10)
	if os.clock() - c.at < minimum then
		return
	end
	s.carry = nil
	c.model:Destroy()
	setSpeed(s)
	local d = s.data
	local def = Config.Goofs[c.goof.id]
	local glory = Logic.depositGlory(c.goof)
	local goof: Goof = { id = c.goof.id, m = c.goof.m }

	if c.kind == "base" and c.victim then
		local owner = sessions[c.victim]
		if not owner or not table.find(owner.data.goofs, c.goof) then
			return
		end
		table.remove(owner.data.goofs, table.find(owner.data.goofs, c.goof) :: number)
		owner.stolen[c.goof] = nil
		table.insert(owner.robbed, os.clock())
		owner.revenge[s.player.UserId] = true
		local insurance = math.floor(Logic.goofIncome(c.goof) * Logic.multiplier(owner.data, false) * Config.InsuranceSeconds)
		owner.data.coins += insurance
		owner.dirty = true
		showBase(owner)
		tell(owner.player, "bad", "robbed", s.player.DisplayName, insurance)
		glory = if victimCount(s, c.victim) then Config.StealGlory + glory // 2 else 0
		if s.revenge[c.victim.UserId] then
			s.revenge[c.victim.UserId] = nil
			glory *= 2
			tell(s.player, "good", "revenge")
		end
		d.stats.steals += 1
		quest(s, "steal", 1)
	else
		d.stats.deposits += 1
		quest(s, "deposit", 1)
		if def.tier >= 2 then
			quest(s, "rare", 1)
		end
		if def.tier >= 3 then
			quest(s, "epic", 1)
		end
		if goof.m ~= "none" then
			quest(s, "mutant", 1)
		end
		if c.kind == "meteor" then
			quest(s, "meteor", 1)
			tellAll("info", "meteorWon", s.player.DisplayName, def.name)
		end
	end

	store(s, goof)
	local got = giveGlory(s, glory, true)
	tell(s.player, "deposit", "deposit", c.goof.id, goof.m, got)
	local key = tostring(goof.id)
	if not d.index[key] then
		d.index[key] = true
		local gems = def.tier * 3 + def.zone
		d.gems += gems
		tell(s.player, "good", "newGoof", def.name, gems)
	end
	if def.tier == 4 or goof.m == "rainbow" then
		tellAll("info", "bigFind", s.player.DisplayName, def.name)
	end
	s.dirty = true
end

-- Loot in the zones -----------------------------------------------------------------------------------
type Spot = { zone: number, position: Vector3, id: number, model: Model?, at: number }
local spots: { Spot } = {}

local function fillSpot(spot: Spot)
	if spot.model then
		spot.model:Destroy()
	end
	local z = World.zones[spot.zone]
	local id = Logic.rollGoof(spot.zone, rng:NextNumber())
	local position = spot.position + Vector3.new(0, Builder.lift(id) + 0.2, 0)
	local model = Builder.build(id, "none", CFrame.lookAt(position, position + Vector3.new(-z.side, 0, 0)), false)
	Builder.label(model, id, "none")
	local prompt = Instance.new("ProximityPrompt")
	prompt.HoldDuration = 0.4
	prompt.MaxActivationDistance = 9
	prompt.RequiresLineOfSight = false
	prompt.ObjectText = Config.Goofs[id].name
	prompt.ActionText = "Grab"
	prompt.Parent = model.PrimaryPart
	prompt.Triggered:Connect(function(who)
		local s = sessions[who]
		local r = rootOf(who)
		if not s or not r or spot.model ~= model then
			return
		end
		if s.carry then
			return tell(who, "bad", "handsFull")
		end
		if (r.Position - spot.position).Magnitude > 18 then
			return
		end
		spot.model = nil
		spot.at = os.clock()
		model:Destroy()
		local goof = rollFor(s, id)
		startCarry(s, "zone", goof)
		tell(who, "grab", "grab", spot.zone, id, goof.m)
		return
	end)
	model.Parent = workspace
	CollectionService:AddTag(model, "Goof")
	spot.id = id
	spot.model = model
	spot.at = os.clock()
end

for i, z in World.zones do
	for _, position in z.spots do
		local spot: Spot = { zone = i, position = position, id = 0, model = nil, at = 0 }
		table.insert(spots, spot)
		fillSpot(spot)
	end
end

-- The meteor event: one strong goof in the plaza that everybody fights for -----------------------------
dropMeteor = function(goof: Goof, position: Vector3): ()
	if meteor then
		meteor.model:Destroy()
	end
	local at = Vector3.new(position.X, 0.6 + Builder.lift(goof.id), position.Z)
	local model = Builder.build(goof.id, goof.m, CFrame.new(at), false)
	Builder.label(model, goof.id, goof.m)
	local beam = Instance.new("Part")
	beam.Name = "Beacon"
	beam.Shape = Enum.PartType.Cylinder
	beam.Size = Vector3.new(160, 5, 5)
	beam.CFrame = CFrame.new(at.X, 80, at.Z) * CFrame.Angles(0, 0, math.pi / 2)
	beam.Color = Color3.fromRGB(255, 80, 120)
	beam.Material = Enum.Material.Neon
	beam.Transparency = 0.6
	beam.Anchored = true
	beam.CanCollide = false
	beam.CanTouch = false
	beam.CanQuery = false
	beam.CastShadow = false
	beam.Parent = model
	local prompt = Instance.new("ProximityPrompt")
	prompt.HoldDuration = 0.8
	prompt.MaxActivationDistance = 9
	prompt.RequiresLineOfSight = false
	prompt.ObjectText = "☄️ " .. Config.Goofs[goof.id].name
	prompt.ActionText = "Grab"
	prompt.Parent = model.PrimaryPart
	local mine = { goof = goof, model = model, position = at }
	prompt.Triggered:Connect(function(who)
		local s = sessions[who]
		local r = rootOf(who)
		if not s or not r or meteor ~= mine then
			return
		end
		if s.carry then
			return tell(who, "bad", "handsFull")
		end
		if (r.Position - at).Magnitude > 18 then
			return
		end
		meteor = nil
		model:Destroy()
		startCarry(s, "meteor", goof)
		tellAll("alarm", "meteorTaken", who.DisplayName)
		return
	end)
	model.Parent = workspace
	meteor = mine
end

local function startEvent(key: string)
	event.key = key
	event.ends = os.clock() + Config.EventTime
	if key == "meteor" then
		local best = 1
		for _, s in sessions do
			for _, goof in s.data.goofs do
				best = math.max(best, Config.Goofs[goof.id].zone)
			end
		end
		dropMeteor({ id = Logic.rollGoof(best, rng:NextNumber(), 3), m = "gold" }, Vector3.new(0, 0, 32))
	end
	tellAll("event", "event_" .. key)
	for _, s in sessions do
		s.dirty = true
	end
end

local function stopEvent()
	event.key = ""
	event.nextAt = os.clock() + Config.EventGap
	if meteor then
		meteor.model:Destroy()
		meteor = nil
	end
	for _, s in sessions do
		s.dirty = true
	end
end

-- Guards ---------------------------------------------------------------------------------------------
type Guard = { zone: World.Zone, position: Vector3, wake: number, model: Model, awake: boolean, angle: number }
local guards: { Guard } = {}
for i, z in World.zones do
	guards[i] = { zone = z, position = z.home, wake = 0, model = z.guard, awake = false, angle = 0 }
end

local function flat(v: Vector3): Vector3
	return Vector3.new(v.X, 0, v.Z)
end

local function stepGuard(gu: Guard, index: number, dt: number)
	local now = os.clock()
	local target: Session?, distance = nil, math.huge
	for player, s in sessions do
		if s.carry and s.carry.kind == "zone" and now > s.noCatchUntil then
			local r = rootOf(player)
			if r and World.inZone(gu.zone, r.Position) then
				local d = (flat(r.Position) - flat(gu.position)).Magnitude
				if d < distance then
					target, distance = s, d
				end
			end
		end
	end
	local goal, speed
	if target then
		if not gu.awake then
			gu.awake = true
			gu.wake = now + Config.Zone.wakeDelay
			gu.model:SetAttribute("Awake", true)
		end
		local r = rootOf(target.player) :: BasePart
		goal = Vector3.new(r.Position.X, gu.position.Y, r.Position.Z)
		speed = if now < gu.wake then 0 else Config.Zones[index].guard * (if event.key == "sleepy" then 0.6 else 1)
	else
		if gu.awake then
			gu.awake = false
			gu.model:SetAttribute("Awake", false)
		end
		goal, speed = gu.zone.home, 24
	end
	local offset = goal - gu.position
	local step = speed * dt
	if offset.Magnitude > 0.1 and step > 0 then
		gu.position = if offset.Magnitude <= step then goal else gu.position + offset.Unit * step
		gu.model:SetAttribute("Pos", gu.position)
	end
	if target and now >= gu.wake and (flat(gu.position) - flat(goal)).Magnitude < Config.Zone.catchRadius then
		local player = target.player
		target.noCatchUntil = now + 2
		loseCarry(target)
		tell(player, "caught", "caught", Config.Zones[index].guardName, Config.Zones[index].need)
		local character = player.Character
		if character then
			character:PivotTo(CFrame.new(gu.zone.gate + Vector3.new(0, 1, 0)))
		end
	end
end

-- Slapping ---------------------------------------------------------------------------------------------
local function slap(s: Session)
	local now = os.clock()
	local r = rootOf(s.player)
	if not r or now - s.lastSlap < Config.SlapCooldown or s.carry then
		return
	end
	s.lastSlap = now
	local best: Session?, bestDistance = nil, Config.SlapRange
	for player, other in sessions do
		local o = rootOf(player)
		if other ~= s and o then
			local to = o.Position - r.Position
			local front = to.Magnitude < 3 or to.Unit:Dot(r.CFrame.LookVector) > 0.1
			-- somebody with loot is always the better target
			local d = to.Magnitude - (if other.carry and other.carry.kind ~= "zone" then 6 else 0)
			if front and to.Magnitude < Config.SlapRange and d < bestDistance then
				best, bestDistance = other, d
			end
		end
	end
	if not best then
		return
	end
	local o = rootOf(best.player) :: BasePart
	local push = flat(o.Position - r.Position)
	push = if push.Magnitude > 0.1 then push.Unit else r.CFrame.LookVector
	tell(best.player, "slapped", "slapped", push * 45 + Vector3.new(0, 28, 0))
	tell(s.player, "hit", "hit")
	local c = best.carry
	if c and c.kind ~= "zone" then
		local mine = c.kind == "base" and c.victim == s.player
		loseCarry(best, "slappedDown", s.player.DisplayName)
		if mine then
			tell(s.player, "good", "defended")
			if victimCount(s, best.player) then
				giveGlory(s, Config.DefendGlory, false)
			end
		end
	end
end

local function giveGlove(s: Session)
	local tool = Instance.new("Tool")
	tool.Name = "Slap Glove"
	tool.CanBeDropped = false
	tool.RequiresHandle = true
	local handle = Instance.new("Part")
	handle.Name = "Handle"
	handle.Size = Vector3.new(1.1, 1.3, 0.6)
	handle.Color = Color3.fromRGB(255, 90, 120)
	handle.Material = Enum.Material.SmoothPlastic
	handle.CanCollide = false
	handle.Massless = true
	handle.Parent = tool
	for i = 0, 3 do
		local finger = Instance.new("Part")
		finger.Size = Vector3.new(0.24, 0.8, 0.5)
		finger.Color = Color3.fromRGB(255, 130, 150)
		finger.Material = Enum.Material.SmoothPlastic
		finger.CanCollide = false
		finger.Massless = true
		finger.CFrame = handle.CFrame * CFrame.new(-0.42 + i * 0.28, 0.95, 0)
		local w = Instance.new("WeldConstraint")
		w.Part0 = handle
		w.Part1 = finger
		w.Parent = finger
		finger.Parent = tool
	end
	tool.Activated:Connect(function()
		slap(s)
	end)
	tool.Parent = s.player:FindFirstChildOfClass("Backpack")
end

-- Trails ----------------------------------------------------------------------------------------------------
local function wearTrail(s: Session)
	local r = rootOf(s.player)
	if not r then
		return
	end
	for _, name in { "GoofTrail", "GoofTrailA", "GoofTrailB" } do
		local old = r:FindFirstChild(name)
		if old then
			old:Destroy()
		end
	end
	for _, def in Config.Trails do
		if def.key == s.data.trail then
			local a, b = Instance.new("Attachment"), Instance.new("Attachment")
			a.Name, b.Name = "GoofTrailA", "GoofTrailB"
			a.Position, b.Position = Vector3.new(0, 1.2, 0.4), Vector3.new(0, -2, 0.4)
			a.Parent, b.Parent = r, r
			local trail = Instance.new("Trail")
			trail.Name = "GoofTrail"
			trail.Attachment0, trail.Attachment1 = a, b
			trail.Color = ColorSequence.new(def.a, def.b)
			trail.Transparency = NumberSequence.new(0.1, 1)
			trail.Lifetime = 0.7
			trail.LightEmission = 0.4
			trail.FaceCamera = true
			trail.Parent = r
		end
	end
end

-- Wishes of the client --------------------------------------------------------------------------------------
local function claimQuest(s: Session, index: any)
	local d = s.data
	if type(index) ~= "number" then
		return
	end
	local q = d.daily.quests[index]
	if not q or q.claimed or q.have < q.goal then
		return
	end
	q.claimed = true
	local reward = Config.QuestRewards[index]
	d.gems += reward.gems
	tell(s.player, "good", "questReward", reward.gems, reward.glory)
	giveGlory(s, reward.glory, false)
	for _, other in d.daily.quests do
		if not other.claimed then
			return
		end
	end
	if not d.daily.bonus then
		d.daily.bonus = true
		d.gems += Config.QuestBonus.gems
		d.goldRuns += Config.QuestBonus.goldRuns
		tell(s.player, "banner", "questBonus", Config.QuestBonus.gems, Config.QuestBonus.goldRuns)
	end
end

local ACTIONS: { [string]: (Session, any) -> () } = {
	quest = claimQuest,
	upgrade = function(s, kind)
		if type(kind) ~= "string" or not (Config.Upgrades :: any)[kind] then
			return
		end
		local cost = Logic.upgradeCost(kind, s.data.up[kind])
		if not cost then
			return
		end
		if s.data.coins < cost then
			return tell(s.player, "bad", "tooPoor")
		end
		s.data.coins -= cost
		s.data.up[kind] += 1
		tell(s.player, "buy", "bought")
		quest(s, "upgrade", 1)
		return
	end,
	rebirth = function(s)
		local d = s.data
		local cost = Logic.rebirthCost(d.rebirths)
		if d.coins < cost then
			return tell(s.player, "bad", "tooPoor")
		end
		d.rebirths += 1
		d.coins = 0
		d.speed = 0
		d.up.train, d.up.luck, d.up.shield = 0, 0, 0 -- slots and goofs stay
		d.gems += 25
		setSpeed(s)
		tell(s.player, "banner", "reborn", d.rebirths)
		giveGlory(s, 100 * d.rebirths, false)
		return
	end,
	trail = function(s, key)
		for _, def in Config.Trails do
			if def.key == key then
				if not s.data.trails[key] then
					if s.data.gems < def.price then
						return tell(s.player, "bad", "noGems")
					end
					s.data.gems -= def.price
					s.data.trails[key] = true
					tell(s.player, "buy", "bought")
				end
				s.data.trail = if s.data.trail == key then "" else key
				wearTrail(s)
			end
		end
		return
	end,
	code = function(s, text)
		if type(text) ~= "string" or #text > 30 then
			return
		end
		local code = string.upper((string.gsub(text, "%s", "")))
		local reward = Config.Codes[code]
		if not reward then
			return tell(s.player, "bad", "codeWrong")
		elseif s.data.codes[code] then
			return tell(s.player, "bad", "codeUsed")
		end
		s.data.codes[code] = true
		s.data.gems += reward.gems
		s.data.goldRuns += reward.goldRuns
		tell(s.player, "good", "codeOk", reward.gems, reward.goldRuns)
		return
	end,
	hello = function() end, -- the client is ready and wants its first state
}

ActionEvent.OnServerEvent:Connect(function(player: Player, name: any, argument: any)
	local s = sessions[player]
	if not s or type(name) ~= "string" then
		return
	end
	s.calls += 1
	if s.calls > 15 then -- per second, reset below
		return
	end
	local action = ACTIONS[name]
	if action then
		action(s, argument)
		s.dirty = true
	end
end)

-- Players ---------------------------------------------------------------------------------------------------
local function onCharacter(s: Session, character: Model)
	local humanoid = character:WaitForChild("Humanoid", 10) :: Humanoid?
	local head = character:WaitForChild("Head", 10) :: BasePart?
	if not humanoid or not head or not s.player.Parent then
		return
	end
	humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
	humanoid.Died:Once(function()
		loseCarry(s)
		task.wait(2.5)
		if s.player.Parent and sessions[s.player] == s then
			s.player:LoadCharacterAsync()
		end
	end)
	local gui = Instance.new("BillboardGui")
	gui.Name = "RankTag"
	gui.Size = UDim2.fromScale(8, 2)
	gui.StudsOffset = Vector3.new(0, 2.6, 0)
	gui.MaxDistance = 100
	gui.LightInfluence = 0
	gui.Adornee = head
	local function line(y: number, height: number): TextLabel
		local t = Instance.new("TextLabel")
		t.BackgroundTransparency = 1
		t.Size = UDim2.fromScale(1, height)
		t.Position = UDim2.fromScale(0, y)
		t.Font = Enum.Font.FredokaOne
		t.TextScaled = true
		t.TextColor3 = Color3.new(1, 1, 1)
		local stroke = Instance.new("UIStroke")
		stroke.Thickness = 2
		stroke.Color = Color3.fromRGB(30, 30, 45)
		stroke.Parent = t
		t.Parent = gui
		return t
	end
	s.tag = { gui = gui, place = line(0, 0.55), rank = line(0.55, 0.42) }
	gui.Parent = head
	updateTag(s)
	setSpeed(s)
	wearTrail(s)
	giveGlove(s)
	if king == s.player then
		crown(s.player, true)
	end
end

local function freeBase(): World.Base?
	for _, b in World.bases do
		local used = false
		for _, s in sessions do
			used = used or s.base == b
		end
		if not used then
			return b
		end
	end
	return nil
end

local function join(player: Player)
	local data = Data.load(player.UserId, function()
		return player.Parent ~= nil
	end)
	if not player.Parent then
		if data then
			Data.save(player.UserId, data, true)
		end
		return
	end
	if not data then
		player:Kick("Your save could not be loaded. Nothing is lost, please join again in a minute.")
		return
	end
	local base = freeBase()
	if not base then
		Data.save(player.UserId, data, true)
		player:Kick("This server is full, please join another one.")
		return
	end

	local now = os.time()
	local s: Session = {
		player = player, data = data, base = base, carry = nil, stolen = {}, models = {},
		robbed = {}, revenge = {}, shieldUntil = 0, shieldReady = 0, training = false, trainSum = 0,
		since = os.clock(), dirty = true, lastSlap = 0, lastCollect = 0, calls = 0, place = 0, noCatchUntil = 0,
		tag = nil,
	}
	sessions[player] = s

	Logic.newDay(data, now, rint)
	Logic.newWeek(data, now)
	local away = Logic.offline(data, now)
	data.pending += away
	data.lastSeen = now
	local loginGems = Logic.login(data, now)
	if loginGems then
		data.gems += loginGems
	end

	local stats = Instance.new("Folder")
	stats.Name = "leaderstats"
	local rank = Instance.new("StringValue")
	rank.Name = "Rank"
	rank.Parent = stats
	local week = Instance.new("IntValue")
	week.Name = "🏆 Week"
	week.Parent = stats
	stats.Parent = player

	base.sign.Text = player.DisplayName
	player.RespawnLocation = base.spawn
	player.CharacterAdded:Connect(function(character)
		onCharacter(s, character)
	end)
	player.CharacterRemoving:Connect(function()
		loseCarry(s)
	end)
	showBase(s)
	updateRanking(false)
	player:LoadCharacterAsync()

	task.wait(3) -- let the screen load before the greetings
	if sessions[player] ~= s then
		return
	end
	if away > 0 then
		tell(player, "coins", "offline", away)
	end
	if loginGems then
		tell(player, "banner", "login", data.login.streak, loginGems)
	end
	-- last week's world ranking
	if data.rewardedWeek ~= Logic.weekId(now) then
		local place = Boards.lastPlace(player.UserId)
		if place and sessions[player] == s then
			data.rewardedWeek = Logic.weekId(now)
			data.champion = place
			local gems = Logic.weekGems(place)
			if gems > 0 then
				data.gems += gems
				tell(player, "banner", "weekReward", place, gems)
			end
			s.dirty = true
		end
	end
	for place = 1, 3 do
		local row = Boards.week[place]
		if row and row.id == player.UserId then
			tellAll("king", "starJoined", player.DisplayName, place)
		end
	end
end

local saving = 0
local function leave(player: Player)
	local s = sessions[player]
	if not s then
		return
	end
	loseCarry(s)
	-- thieves with a goof of this player lose it, it stays with its owner
	for _, other in sessions do
		if other.carry and other.carry.kind == "base" and other.carry.victim == player then
			loseCarry(other, "ownerLeft")
		end
	end
	sessions[player] = nil
	for _, model in s.models do
		model:Destroy()
	end
	s.base.sign.Text = "…"
	s.base.shield.Transparency = 1
	s.base.collectText.Text = "$0"
	s.base.shieldText.Text = "🛡️"
	if king == player then
		king = nil
	end
	updateRanking(true)
	s.data.lastSeen = os.time()
	saving += 1
	Boards.submit(player.UserId, s.data)
	Data.save(player.UserId, s.data, true)
	saving -= 1
end

Players.PlayerAdded:Connect(join)
Players.PlayerRemoving:Connect(leave)
for _, player in Players:GetPlayers() do
	task.spawn(join, player)
end

game:BindToClose(function()
	for player in table.clone(sessions) do
		task.spawn(leave, player)
	end
	local limit = os.clock() + 25
	while saving > 0 and os.clock() < limit do
		task.wait(0.1)
	end
end)

Boards.newChampion = function(row)
	tellAll("king", "worldKing", row.name)
end

-- Loops ---------------------------------------------------------------------------------------------------------
local function collect(s: Session)
	local d = s.data
	local now = os.clock()
	if d.pending < 1 or now - s.lastCollect < 1 then
		return
	end
	-- only a real pile counts for the quest, so standing on the pad does not finish it
	local gap = now - s.lastCollect
	if gap >= 20 then
		quest(s, "collect", 1)
	end
	s.lastCollect = now
	local amount = math.floor(d.pending)
	d.pending -= amount
	d.coins += amount
	d.stats.collects += 1
	if gap > 4 then -- no message every second while somebody stands on the pad
		tell(s.player, "coins", "collect", amount)
	end
	s.dirty = true
end

local function near(a: Vector3, b: Vector3, radius: number): boolean
	return (flat(a) - flat(b)).Magnitude < radius and math.abs(a.Y - b.Y) < 9
end

-- ten times per second: guards and everything that depends on where players stand
local last = os.clock()
RunService.Heartbeat:Connect(function()
	local now = os.clock()
	local dt = now - last
	if dt < 0.1 then
		return
	end
	last = now
	for i, gu in guards do
		stepGuard(gu, i, math.min(dt, 0.3))
	end
	for player, s in sessions do
		local r = rootOf(player)
		if r then
			local p = r.Position
			if s.carry and World.inBase(s.base, p) then
				deposit(s)
			end
			if near(p, s.base.collect, 5) then
				collect(s)
			end
			if near(p, s.base.shieldPad, 5) and now >= s.shieldReady then
				s.shieldUntil = now + Logic.shieldTime(s.data)
				s.shieldReady = s.shieldUntil + Config.ShieldCooldown
				tell(player, "good", "shieldOn", Logic.shieldTime(s.data))
			end
			local training = World.onTreadmill(p)
			if training ~= s.training then
				s.training = training
				player:SetAttribute("Training", training)
			end
		end
	end
end)

-- once per second: income, training, texts, event clock
task.spawn(function()
	while true do
		task.wait(1)
		local now = os.clock()
		for player, s in sessions do
			s.calls = 0
			local d = s.data
			d.pending += incomeOf(s)
			s.base.collectText.Text = "💰 $" .. Logic.format(d.pending)
			local shielded = s.shieldUntil > now
			s.base.shield.Transparency = if shielded then 0 else 1
			s.base.shieldText.Text = if shielded
				then "🛡️ " .. math.ceil(s.shieldUntil - now) .. "s"
				elseif s.shieldReady > now then "⏳ " .. math.ceil(s.shieldReady - now) .. "s"
				else "🛡️ READY"
			if s.training and rootOf(player) then
				local gain = Logic.trainGain(d)
				d.speed += gain
				setSpeed(s)
				tell(player, "train", "train", gain)
				quest(s, "train", 1)
			end
			if Logic.newDay(d, os.time(), rint) then
				local gems = Logic.login(d, os.time())
				if gems then
					d.gems += gems
					tell(player, "banner", "login", d.login.streak, gems)
				end
				s.dirty = true
			end
			if Logic.newWeek(d, os.time()) then
				updateRanking(false)
				s.dirty = true
			end
		end
		if event.key ~= "" and now >= event.ends then
			stopEvent()
		elseif event.key == "" and now >= event.nextAt and next(sessions) then
			startEvent(nextEvent())
		end
		for _, spot in spots do
			local wait = if spot.model then Config.Zone.refresh else Config.Zone.respawn
			if now - spot.at > wait then
				-- do not swap a goof under somebody's nose
				local busy = false
				for player in sessions do
					local r = rootOf(player)
					busy = busy or (r ~= nil and spot.model ~= nil and (r.Position - spot.position).Magnitude < 25)
				end
				if not busy then
					fillSpot(spot)
				end
			end
		end
	end
end)

-- at most four state updates per second and player
task.spawn(function()
	while true do
		task.wait(0.25)
		for _, s in sessions do
			if s.dirty then
				sendState(s)
			end
		end
	end
end)

local function refreshBoards()
	local week, all = {}, {}
	for player, s in sessions do
		Boards.submit(player.UserId, s.data)
		table.insert(week, { id = player.UserId, name = player.DisplayName, value = s.data.week.glory })
		table.insert(all, { id = player.UserId, name = player.DisplayName, value = s.data.glory })
	end
	Boards.refresh(week, all)
	for _, s in sessions do
		s.dirty = true
	end
end
task.spawn(function()
	task.wait(6)
	while true do
		refreshBoards()
		task.wait(90)
	end
end)

task.spawn(function()
	while true do
		task.wait(120)
		for player, s in table.clone(sessions) do
			if sessions[player] == s then
				s.data.lastSeen = os.time()
				Data.save(player.UserId, s.data, false)
				task.wait(0.5)
			end
		end
	end
end)
