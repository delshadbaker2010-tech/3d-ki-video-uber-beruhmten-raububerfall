--!strict
-- Interface and feedback for one player. Decides nothing, only shows what the server says.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local CollectionService = game:GetService("CollectionService")
local ProximityPromptService = game:GetService("ProximityPromptService")
local LocalizationService = game:GetService("LocalizationService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Logic = require(Shared.Logic)
local Strings = require(Shared.Strings)
local Ui = require(script.Parent.Ui)
local Sfx = require(script.Parent.Sfx)
local Effects = require(script.Parent.Effects)

local me = Players.LocalPlayer
local remotes = ReplicatedStorage:WaitForChild("Remotes")
local StateEvent = remotes:WaitForChild("State") :: RemoteEvent
local NotifyEvent = remotes:WaitForChild("Notify") :: RemoteEvent
local ActionEvent = remotes:WaitForChild("Action") :: RemoteEvent

Strings.setLocale(LocalizationService.RobloxLocaleId)
local T = Strings.get
local F = Logic.format
local state: any = nil
local stateAt = 0

local function act(name: string, argument: any?)
	ActionEvent:FireServer(name, argument)
end

-- Screen -----------------------------------------------------------------------------------
local gui: ScreenGui = Ui.make("ScreenGui", me:WaitForChild("PlayerGui"), {
	Name = "Goof", ResetOnSpawn = false, IgnoreGuiInset = false, ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
})
Effects.setGui(gui)
-- Everything lives in scaled layers, so it fits on phones as well.
local scales: { UIScale } = {}
local function layer(props: { [string]: any }): Frame
	local f = Ui.make("Frame", gui, { BackgroundTransparency = 1 })
	for k, v in props do
		f[k] = v
	end
	table.insert(scales, Ui.make("UIScale", f, {}))
	return f
end
local function rescale()
	local size = gui.AbsoluteSize
	local s = math.clamp(math.min(size.X / 1250, size.Y / 760), 0.45, 1.35)
	for _, scale in scales do
		scale.Scale = s
	end
end

-- Left: money and buttons
local left = layer({ AnchorPoint = Vector2.new(0, 0.5), Position = UDim2.new(0, 12, 0.46, 0), Size = UDim2.fromOffset(200, 510) })
local function pill(y: number, icon: string, color: Color3): (Frame, TextLabel)
	local f = Ui.box(left, color, { Position = UDim2.fromOffset(0, y), Size = UDim2.fromOffset(190, 42) })
	Ui.shine(f)
	Ui.label(f, icon, 26, { Size = UDim2.fromOffset(42, 42) })
	return f, Ui.label(f, "0", 26, { Position = UDim2.fromOffset(44, 0), Size = UDim2.new(1, -50, 1, 0), TextXAlignment = Enum.TextXAlignment.Left })
end
local coinPill, coinText = pill(0, "💰", Ui.YELLOW)
local gemPill, gemText = pill(76, "💎", Ui.BLUE)
local speedPill, speedText = pill(122, "👟", Ui.GREEN)
local incomeText = Ui.label(left, "", 19, { Position = UDim2.fromOffset(4, 45), Size = UDim2.fromOffset(190, 26), TextColor3 = Color3.fromRGB(140, 255, 140), TextXAlignment = Enum.TextXAlignment.Left })
local grid = Ui.make("Frame", left, { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 178), Size = UDim2.fromOffset(190, 330) })
Ui.make("UIGridLayout", grid, { CellSize = UDim2.fromOffset(88, 74), CellPadding = UDim2.fromOffset(9, 9), SortOrder = Enum.SortOrder.LayoutOrder })

-- Top: rank and place
local top = layer({ AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 6), Size = UDim2.fromOffset(460, 150) })
local rankBack, rankFill = Ui.bar(top, Ui.PURPLE, { Position = UDim2.fromOffset(0, 0), Size = UDim2.fromOffset(460, 40) })
local rankName = Ui.label(rankBack, "", 23, { Size = UDim2.new(0.6, 0, 1, 0), Position = UDim2.fromOffset(12, 0), TextXAlignment = Enum.TextXAlignment.Left, ZIndex = 3 })
local rankNumbers = Ui.label(rankBack, "", 18, { Size = UDim2.new(0.5, -12, 1, 0), Position = UDim2.fromScale(0.5, 0), TextXAlignment = Enum.TextXAlignment.Right, ZIndex = 3 })
local placeText = Ui.label(top, "", 34, { Position = UDim2.fromOffset(0, 44), Size = UDim2.fromOffset(460, 38), TextColor3 = Ui.YELLOW })
local chaseText = Ui.label(top, "", 19, { Position = UDim2.fromOffset(-40, 82), Size = UDim2.fromOffset(540, 24) })
local eventPill = Ui.box(top, Ui.PINK, { Position = UDim2.fromOffset(110, 112), Size = UDim2.fromOffset(240, 34), Visible = false })
local eventText = Ui.label(eventPill, "", 20, { Size = UDim2.fromScale(1, 1) })

-- Bottom: hints
local bottom = layer({ AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -86), Size = UDim2.fromOffset(620, 100) })
local hint = Ui.label(bottom, "", 27, { Size = UDim2.fromScale(1, 0.6), Position = UDim2.fromScale(0, 0.4), TextColor3 = Ui.CREAM })
local goldText = Ui.label(bottom, "", 20, { Size = UDim2.fromScale(1, 0.3), TextColor3 = Ui.YELLOW })
local saveText = Ui.label(gui, T("notSaving"), 14, { AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -8, 1, -6), Size = UDim2.fromOffset(330, 18), TextXAlignment = Enum.TextXAlignment.Right, Visible = false })

-- Red edges while a guard is chasing
local danger = Ui.make("Frame", gui, { BackgroundTransparency = 1, Size = UDim2.new(1, -16, 1, -16), Position = UDim2.fromOffset(8, 8), ZIndex = 0 })
local dangerStroke = Ui.make("UIStroke", danger, { Thickness = 16, Color = Ui.RED, Transparency = 1 }) :: UIStroke

-- Messages ------------------------------------------------------------------------------------
local TOAST_HIGH, TOAST_LOW = UDim2.fromScale(0.5, 0.26), UDim2.fromScale(0.5, 0.84) -- below an open window
local toasts = layer({ AnchorPoint = Vector2.new(0.5, 0), Position = TOAST_HIGH, Size = UDim2.fromOffset(640, 230), ZIndex = 20 })
Ui.list(toasts, 6)
local toastCount = 0
local function toast(text: string, color: Color3)
	toastCount += 1
	local all: { TextLabel } = {}
	for _, c in toasts:GetChildren() do
		if c:IsA("TextLabel") then
			table.insert(all, c)
		end
	end
	table.sort(all, function(a: TextLabel, b: TextLabel)
		return a.LayoutOrder < b.LayoutOrder
	end)
	if #all >= 4 then
		all[1]:Destroy()
	end
	local t = Ui.label(toasts, text, 25, { Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, TextColor3 = color, LayoutOrder = toastCount })
	Ui.pop(t)
	task.delay(3.2, function()
		if t.Parent then
			local s = t:FindFirstChildOfClass("UIStroke")
			TweenService:Create(t, TweenInfo.new(0.4), { TextTransparency = 1 }):Play()
			if s then
				TweenService:Create(s, TweenInfo.new(0.4), { Transparency = 1 }):Play()
			end
			task.wait(0.4)
			t:Destroy()
		end
	end)
end

-- Big messages wait for each other, so that none is lost.
local queue: { { text: string, color: Color3, sub: string?, confetti: number, sound: () -> () } } = {}
local showing = false
local function banner(text: string, color: Color3, sub: string?, confetti: number, sound: () -> ())
	if #queue < 5 then
		table.insert(queue, { text = text, color = color, sub = sub, confetti = confetti, sound = sound })
	end
	if showing then
		return
	end
	showing = true
	task.spawn(function()
		while #queue > 0 do
			local b = table.remove(queue, 1) :: any
			local f = layer({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.4), Size = UDim2.fromOffset(900, 170), ZIndex = 30 })
			rescale()
			local inner = Ui.make("Frame", f, { BackgroundColor3 = b.color, BackgroundTransparency = 0.1, Size = UDim2.fromScale(1, 1), AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5) })
			Ui.make("UIGradient", inner, { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.25, 0.1), NumberSequenceKeypoint.new(0.75, 0.1), NumberSequenceKeypoint.new(1, 1) }) })
			Ui.label(inner, b.text, 46, { Size = UDim2.new(1, 0, if b.sub then 0.6 else 1, 0), Position = UDim2.fromScale(0, if b.sub then 0.05 else 0) })
			if b.sub then
				Ui.label(inner, b.sub, 28, { Size = UDim2.fromScale(1, 0.32), Position = UDim2.fromScale(0, 0.62), TextColor3 = Ui.CREAM })
			end
			Ui.pop(inner, 0.2)
			b.sound()
			if b.confetti > 0 then
				Effects.confetti(b.confetti)
			end
			task.wait(2.3)
			table.remove(scales, table.find(scales, f:FindFirstChildOfClass("UIScale") :: UIScale) :: number)
			f:Destroy()
		end
		showing = false
	end)
end

-- Windows ----------------------------------------------------------------------------------------
local window = layer({ AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.53), Size = UDim2.fromOffset(620, 470), Visible = false, ZIndex = 10 })
local panel = Ui.box(window, Ui.CREAM, { Size = UDim2.fromScale(1, 1), AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5) })
local head = Ui.box(panel, Ui.PURPLE, { Size = UDim2.new(1, 0, 0, 56) })
Ui.shine(head)
local headText = Ui.label(head, "", 32, { Size = UDim2.new(1, -120, 1, 0), Position = UDim2.fromOffset(60, 0) })
local body: ScrollingFrame = Ui.make("ScrollingFrame", panel, {
	BackgroundTransparency = 1, Position = UDim2.fromOffset(14, 66), Size = UDim2.new(1, -28, 1, -78), CanvasSize = UDim2.new(),
	AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 8, ScrollBarImageColor3 = Ui.PURPLE, ScrollingDirection = Enum.ScrollingDirection.Y,
})
local openName: string? = nil
local refreshers: { () -> () } = {} -- update the open window without rebuilding it

local function close()
	openName = nil
	window.Visible = false
	refreshers = {}
	bottom.Visible = true
	toasts.Position = TOAST_HIGH
end
Ui.button(head, "X", Ui.RED, 26, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -8, 0.5, 0), Size = UDim2.fromOffset(42, 42) }, close)

local function row(height: number, color: Color3, order: number): Frame
	return Ui.box(body, color, { Size = UDim2.new(1, -16, 0, height), LayoutOrder = order })
end
local ROW = Color3.fromRGB(128, 112, 205)
local LEFT = Enum.TextXAlignment.Left
local function onRefresh(f: () -> ())
	table.insert(refreshers, f)
	f()
end

local WINDOWS: { [string]: { icon: string, color: Color3, build: () -> () } } = {
	quests = { icon = "📜", color = Color3.fromRGB(255, 140, 70), build = function()
		Ui.list(body, 9)
		local headline = Ui.label(body, "", 20, { Size = UDim2.new(1, 0, 0, 26), LayoutOrder = 0, TextColor3 = Ui.YELLOW })
		onRefresh(function()
			local now = workspace:GetServerTimeNow()
			local s = state.login.streak
			headline.Text = T("streak", s, Config.LoginGems[s % #Config.LoginGems + 1]) .. "   ·   " .. T("dailyTitle", Logic.clock((Logic.dayId(now) + 1) * 86400 - now))
		end)
		for i = 1, 3 do
			local r = row(92, ROW, i)
			local title = Ui.label(r, "", 22, { Position = UDim2.fromOffset(14, 6), Size = UDim2.new(1, -170, 0, 44), TextXAlignment = LEFT })
			local back, fill = Ui.bar(r, Ui.GREEN, { Position = UDim2.fromOffset(14, 56), Size = UDim2.new(1, -180, 0, 24) })
			local count = Ui.label(back, "", 16, { Size = UDim2.fromScale(1, 1), ZIndex = 3 })
			local reward = Config.QuestRewards[i]
			Ui.label(r, "+" .. reward.gems .. " 💎  +" .. reward.glory .. " 🏆", 18, { Position = UDim2.new(1, -158, 0, 6), Size = UDim2.fromOffset(148, 24) })
			local b = Ui.button(r, "", Ui.GREEN, 22, { Position = UDim2.new(1, -152, 0, 36), Size = UDim2.fromOffset(136, 46) }, function()
				act("quest", i)
			end)
			onRefresh(function()
				local q = state.daily.quests[i]
				if not q then
					return
				end
				title.Text = T("q_" .. q.kind, q.goal)
				count.Text = q.have .. " / " .. q.goal
				Ui.fill(fill, q.have / q.goal)
				local ready = q.have >= q.goal
				Ui.setButton(b, if q.claimed then T("done") elseif ready then T("claim") else "…", if ready and not q.claimed then Ui.GREEN else Ui.GREY)
			end)
		end
		local bonus = row(56, Ui.YELLOW, 5)
		Ui.label(bonus, T("bonusRow", Config.QuestBonus.gems, Config.QuestBonus.goldRuns), 21, { Size = UDim2.fromScale(1, 1) })
		onRefresh(function()
			bonus.BackgroundColor3 = if state.daily.bonus then Ui.GREEN else Ui.YELLOW
		end)
	end },
	upgrades = { icon = "⬆️", color = Ui.GREEN, build = function()
		Ui.list(body, 9)
		for i, kind in Config.UpgradeOrder do
			local def = (Config.Upgrades :: any)[kind]
			local r = row(86, def.color, i)
			Ui.shine(r)
			Ui.label(r, def.icon, 44, { Position = UDim2.fromOffset(6, 0), Size = UDim2.new(0, 70, 1, 0) })
			local title = Ui.label(r, "", 26, { Position = UDim2.fromOffset(80, 8), Size = UDim2.new(1, -250, 0, 32), TextXAlignment = LEFT })
			Ui.label(r, T("u_" .. kind .. "_d"), 18, { Position = UDim2.fromOffset(80, 40), Size = UDim2.new(1, -250, 0, 38), TextXAlignment = LEFT })
			local b = Ui.button(r, "", Ui.GREEN, 22, { Position = UDim2.new(1, -156, 0.5, -27), Size = UDim2.fromOffset(142, 54) }, function()
				act("upgrade", kind)
			end)
			onRefresh(function()
				local level = state.up[kind]
				local cost = Logic.upgradeCost(kind, level)
				title.Text = T("u_" .. kind) .. "  ·  " .. T("level", level)
				Ui.setButton(b, if cost then "$" .. F(cost) else T("max"), if cost and state.coins >= cost then Ui.GREEN else Ui.GREY)
			end)
		end
	end },
	index = { icon = "📖", color = Ui.PINK, build = function()
		local wrap = Ui.make("Frame", body, { BackgroundTransparency = 1, Size = UDim2.new(1, -14, 0, 0), AutomaticSize = Enum.AutomaticSize.Y })
		Ui.list(wrap, 8)
		local n = 0
		for i in Config.Goofs do
			if state.index[tostring(i)] then
				n += 1
			end
		end
		Ui.label(wrap, T("found", n, #Config.Goofs), 24, { Size = UDim2.new(1, 0, 0, 30), LayoutOrder = 0, TextColor3 = Ui.YELLOW })
		for z, zone in Config.Zones do
			local line = Ui.make("Frame", wrap, { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 132), LayoutOrder = z })
			Ui.label(line, T(zone.key), 20, { Size = UDim2.new(1, 0, 0, 24), TextXAlignment = LEFT, TextColor3 = zone.accent:Lerp(Ui.WHITE, 0.4) })
			for tier = 1, 4 do
				local id = (z - 1) * 4 + tier
				local def = Config.Goofs[id]
				local known = state.index[tostring(id)]
				local card = Ui.box(line, if known then def.color else Ui.GREY, { Position = UDim2.new((tier - 1) * 0.25, 3, 0, 28), Size = UDim2.new(0.25, -8, 0, 98) })
				Ui.shine(card)
				Ui.label(card, if known then def.name else "???", 19, { Size = UDim2.new(1, -6, 0, 48), Position = UDim2.fromOffset(3, 2) })
				Ui.label(card, T(Config.Tiers[tier].key), 16, { Size = UDim2.new(1, 0, 0, 20), Position = UDim2.fromOffset(0, 50), TextColor3 = Config.Tiers[tier].color })
				Ui.label(card, "$" .. F(Logic.goofIncome({ id = id, m = "none" })) .. "/s", 17, { Size = UDim2.new(1, 0, 0, 22), Position = UDim2.fromOffset(0, 70) })
			end
		end
	end },
	rebirth = { icon = "♻️", color = Ui.RED, build = function()
		Ui.list(body, 12)
		local now = Ui.label(body, "", 26, { Size = UDim2.new(1, 0, 0, 40), LayoutOrder = 0, TextColor3 = Ui.YELLOW })
		local info = row(210, ROW, 1)
		local text = Ui.label(info, "", 21, { Size = UDim2.new(1, -24, 1, -10), Position = UDim2.fromOffset(12, 5) })
		local back, fill = Ui.bar(body, Ui.GREEN, { Size = UDim2.new(1, -16, 0, 26), LayoutOrder = 2 })
		local share = Ui.label(back, "", 17, { Size = UDim2.fromScale(1, 1), ZIndex = 3 })
		local b = Ui.button(body, "", Ui.GREEN, 26, { Size = UDim2.new(0.8, 0, 0, 58), LayoutOrder = 3 }, function()
			act("rebirth")
		end)
		onRefresh(function()
			local cost = Logic.rebirthCost(state.rebirths)
			now.Text = T("rebirthNow", state.rebirths, 1 + Config.RebirthIncome * state.rebirths)
			text.Text = T("rebirthText", 100 * (state.rebirths + 1))
			share.Text = "$" .. F(state.coins) .. " / $" .. F(cost)
			Ui.fill(fill, state.coins / cost)
			Ui.setButton(b, T("rebirthGo", F(cost)), if state.coins >= cost then Ui.GREEN else Ui.GREY)
		end)
	end },
	trails = { icon = "🌈", color = Ui.BLUE, build = function()
		Ui.list(body, 8)
		for i, def in Config.Trails do
			local r = row(62, Ui.WHITE, i)
			Ui.make("UIGradient", r, { Color = ColorSequence.new(def.a, def.b) })
			Ui.label(r, T("t_" .. def.key), 27, { Position = UDim2.fromOffset(18, 0), Size = UDim2.new(1, -190, 1, 0), TextXAlignment = LEFT })
			local b = Ui.button(r, "", Ui.GREEN, 20, { Position = UDim2.new(1, -164, 0.5, -22), Size = UDim2.fromOffset(150, 44) }, function()
				act("trail", def.key)
			end)
			onRefresh(function()
				if state.trails[def.key] then
					local on = state.trail == def.key
					Ui.setButton(b, T(if on then "off" else "wear"), if on then Ui.RED else Ui.BLUE)
				else
					Ui.setButton(b, def.price .. " 💎", if state.gems >= def.price then Ui.GREEN else Ui.GREY)
				end
			end)
		end
	end },
	ranking = { icon = "🏆", color = Ui.YELLOW, build = function()
		Ui.list(body, 6)
		Ui.label(body, T("weekEnds", Logic.clock(Logic.weekEnds(workspace:GetServerTimeNow()) - workspace:GetServerTimeNow()), Config.WeekRewards[1].gems), 18, { Size = UDim2.new(1, 0, 0, 44), LayoutOrder = 0, TextColor3 = Ui.YELLOW })
		local medal = { "🥇", "🥈", "🥉" }
		local order = 1
		local function add(title: string, rows: { any })
			Ui.label(body, title, 24, { Size = UDim2.new(1, 0, 0, 34), LayoutOrder = order, TextColor3 = Ui.PINK })
			order += 1
			for i, entry in rows do
				local r = row(40, if entry.me then Ui.GREEN elseif i == 1 then Ui.YELLOW else ROW, order)
				order += 1
				Ui.label(r, medal[i] or "#" .. i, 22, { Size = UDim2.fromOffset(60, 40) })
				Ui.label(r, entry.name, 22, { Position = UDim2.fromOffset(64, 0), Size = UDim2.new(1, -220, 1, 0), TextXAlignment = LEFT })
				Ui.label(r, F(entry.glory or entry.value) .. " 🏆", 22, { Position = UDim2.new(1, -160, 0, 0), Size = UDim2.fromOffset(148, 40), TextXAlignment = Enum.TextXAlignment.Right })
			end
		end
		add(T("server"), state.board)
		add(T("world"), state.worldWeek)
	end },
	codes = { icon = "🎟️", color = Ui.PURPLE, build = function()
		Ui.list(body, 18)
		local r = row(76, Ui.WHITE, 1)
		local input: TextBox = Ui.make("TextBox", r, {
			BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Font = Enum.Font.FredokaOne, TextSize = 32, Text = "",
			PlaceholderText = T("codeHint"), TextColor3 = Ui.INK, PlaceholderColor3 = Ui.GREY, ClearTextOnFocus = false,
		})
		Ui.button(body, T("redeem"), Ui.GREEN, 28, { Size = UDim2.new(0.6, 0, 0, 62), LayoutOrder = 2 }, function()
			if #input.Text > 0 then
				act("code", input.Text)
				input.Text = ""
			end
		end)
	end },
}

local function open(name: string)
	if openName == name then
		return close()
	end
	if not state then
		return
	end
	openName = name
	refreshers = {}
	body:ClearAllChildren()
	body.CanvasPosition = Vector2.zero
	headText.Text = WINDOWS[name].icon .. " " .. T(name)
	head.BackgroundColor3 = WINDOWS[name].color
	WINDOWS[name].build()
	window.Visible = true
	bottom.Visible = false
	toasts.Position = TOAST_LOW
	Ui.pop(panel, 0.7)
	return
end

local badges: { [string]: Frame } = {}
for i, name in { "quests", "upgrades", "index", "rebirth", "trails", "ranking", "codes" } do
	local w = WINDOWS[name]
	local b = Ui.button(grid, "", w.color, 10, { LayoutOrder = i }, function()
		open(name)
	end)
	Ui.label(b, w.icon, 34, { Size = UDim2.new(1, 0, 0, 46), Position = UDim2.fromOffset(0, 2) })
	Ui.label(b, T(name), 17, { Size = UDim2.new(1, 0, 0, 22), Position = UDim2.new(0, 0, 1, -26) })
	local badge = Ui.box(b, Ui.RED, { Size = UDim2.fromOffset(26, 26), Position = UDim2.new(1, -18, 0, -8), Visible = false, ZIndex = 5 })
	Ui.label(badge, "!", 20, { Size = UDim2.fromScale(1, 1), ZIndex = 6 })
	badges[name] = badge
end
local musicButton: TextButton
musicButton = Ui.button(grid, "🎵", Ui.GREY, 30, { LayoutOrder = 8 }, function()
	Ui.setButton(musicButton, if Sfx.toggleMusic() then "🎵" else "🔇", Ui.GREY)
end)

-- First steps and gate signs -------------------------------------------------------------------------
local world = workspace:WaitForChild("World")
local function step(): (string?, Vector3?)
	local s = state
	local base = world:FindFirstChild("Base" .. s.base)
	local spawn = base and base:FindFirstChild("Spawn") :: BasePart?
	if not spawn then
		return nil, nil
	end
	if s.stats.deposits == 0 then
		if s.carrying then
			return T("step2"), spawn.Position
		end
		return T("step1", T("bakery")), Vector3.new(-Config.Zone.roadHalf - 60, 1, Config.Zone.firstZ)
	elseif s.stats.collects == 0 then
		return T("step3"), (spawn.CFrame * CFrame.new(0, 0, -25)).Position
	elseif s.rebirths == 0 and s.speed < 8 then
		return T("step4"), Vector3.new(0, 1, -90)
	elseif s.rebirths == 0 and s.up.train + s.up.luck + s.up.slots + s.up.shield == 0 then
		return T("step5"), nil
	end
	return nil, nil
end

local function gateSigns()
	local walk = math.floor(Logic.walkSpeed(state.speed) + 0.5)
	for _, sign in CollectionService:GetTagged("GateSign") do
		local index = sign:GetAttribute("Zone") :: number
		local def = Config.Zones[index]
		local g = sign:FindFirstChildOfClass("SurfaceGui")
		if g then
			local ok = walk >= def.need;
			(g:FindFirstChild("Title") :: TextLabel).Text = index .. "  " .. T(def.key)
			local info = g:FindFirstChild("Info") :: TextLabel
			local far = sign:FindFirstChild("Far")
			local title = far and far:FindFirstChild("Title")
			if title and title:IsA("TextLabel") then
				title.Text = index .. "  " .. T(def.key)
			end
			info.Text = if ok then T("gateOk") else T("gateSlow", def.need, walk)
			info.TextColor3 = if ok then Ui.GREEN else Ui.RED
		end
	end
end

-- State ------------------------------------------------------------------------------------------------
local shownCoins = 0
local lastLevel = 0
StateEvent.OnClientEvent:Connect(function(new: any)
	state = new
	stateAt = os.clock()
	gemText.Text = F(new.gems)
	speedText.Text = T("walk", math.floor(Logic.walkSpeed(new.speed) + 0.5))
	incomeText.Text = T("perSecond", F(new.income))
	local level = Logic.rankLevel(new.glory)
	local tier, stepName = Logic.rankInfo(level)
	local def = Config.RankTiers[tier]
	local low, high = Logic.rankThreshold(level), Logic.rankThreshold(level + 1)
	rankName.Text = def.icon .. " " .. T(def.key) .. " " .. stepName
	rankNumbers.Text = T("nextRank", F(new.glory), F(high))
	rankFill.BackgroundColor3 = def.color
	if level ~= lastLevel then
		rankFill.Size = UDim2.fromScale(0, 1)
		lastLevel = level
	end
	Ui.fill(rankFill, (new.glory - low) / (high - low))
	if new.week == 0 then
		placeText.Text = ""
		chaseText.Text = T("noGlory")
	else
		placeText.Text = T("youAre", new.place)
		placeText.TextColor3 = if new.place == 1 then Ui.YELLOW else Ui.WHITE
		chaseText.Text = if new.ahead then T("toNext", F(new.ahead.gap + 1), new.ahead.name)
			elseif new.behind then T("lead", F(new.behind.gap), new.behind.name)
			else T("alone")
	end
	goldText.Text = if new.goldRuns > 0 then T("goldRuns", new.goldRuns) else ""
	saveText.Visible = not new.saving

	local claim = false
	for _, q in new.daily.quests do
		claim = claim or (q.have >= q.goal and not q.claimed)
	end
	badges.quests.Visible = claim
	local affordable = false
	for _, kind in Config.UpgradeOrder do
		local cost = Logic.upgradeCost(kind, new.up[kind])
		affordable = affordable or (cost ~= nil and new.coins >= cost)
	end
	badges.upgrades.Visible = affordable
	badges.rebirth.Visible = new.coins >= Logic.rebirthCost(new.rebirths)
	gateSigns()
	for _, f in refreshers do
		f()
	end
end)

-- Everything the server tells us ---------------------------------------------------------------------------
local function rootPosition(): Vector3?
	local character = me.Character
	local r = character and character:FindFirstChild("HumanoidRootPart")
	return if r then (r :: BasePart).Position else nil
end
local function sparkle(color: Color3, count: number)
	local p = rootPosition()
	if p then
		Effects.burst(p + Vector3.new(0, 2, 0), color, count)
	end
end
local function fanfare()
	Sfx.play("tada", 1, 0.6)
	Sfx.melody({ 0, 4, 7, 12, 16, 19, 24 }, 0.08, 0.35)
end

local HANDLERS: { [string]: (string, ...any) -> () } = {
	good = function(key, ...)
		toast(T(key, ...), Color3.fromRGB(140, 255, 140))
		Sfx.melody({ 7, 12 }, 0.08)
	end,
	info = function(key, a, b)
		toast(T(key, a, if key == "otherRank" then T(b) else b), Color3.fromRGB(150, 220, 255))
		Sfx.play("plunk", 1.2, 0.3)
	end,
	bad = function(key, ...)
		toast(T(key, ...), Color3.fromRGB(255, 130, 130))
		Sfx.play("bass", 0.9, 0.5)
	end,
	warn = function(key, ...)
		toast(T(key, ...), Ui.YELLOW)
		Sfx.melody({ 7, 3, 0 }, 0.1)
	end,
	quest = function(key)
		toast(T(key), Ui.YELLOW)
		Sfx.melody({ 0, 5, 9, 12 }, 0.07)
	end,
	buy = function(key)
		toast(T(key), Color3.fromRGB(140, 255, 140))
		Sfx.play("switch", 1.1, 0.5)
		Sfx.melody({ 12, 19 }, 0.07)
		sparkle(Ui.GREEN, 20)
	end,
	coins = function(key, ...)
		toast(T(key, ...:: any), Ui.YELLOW)
		Sfx.coin()
		if key ~= "offline" then
			Effects.coins(coinPill, 8, "💰")
		end
	end,
	grab = function(_, _, id, mutation)
		local def = Config.Goofs[id]
		Sfx.play("snap", 1, 0.6)
		if mutation ~= "none" then
			local m = (Config.Mutations :: any)[mutation]
			banner("✨ " .. m.label .. " ✨", m.color, def.name .. "  x" .. m.mult, if mutation == "gold" then 0 else 60, function()
				Sfx.melody({ 12, 16, 19, 24, 28 }, 0.06, 0.4)
			end)
			sparkle(m.color, 50)
		end
		Effects.shake(1)
	end,
	deposit = function(_, id, _, glory)
		local tier = Config.Tiers[Config.Goofs[id].tier]
		toast("+" .. F(glory) .. " 🏆", tier.color)
		Sfx.melody(if Config.Goofs[id].tier >= 3 then { 0, 4, 7, 12, 16 } else { 0, 7, 12 }, 0.07, 0.4)
		sparkle(tier.color, 15 + Config.Goofs[id].tier * 20)
		if Config.Goofs[id].tier == 4 then
			Effects.confetti(80)
		end
	end,
	train = function()
		Sfx.play("ping", 0.6, 0.08)
		Ui.pop(speedPill, 1.06)
	end,
	caught = function(key, ...)
		toast(T(key, ...), Color3.fromRGB(255, 130, 130))
		Sfx.play("splat", 0.9, 0.7)
		Effects.shake(5)
	end,
	alarm = function(key, a, b)
		banner(T(key, a, b), Ui.RED, nil, 0, function()
			for _ = 1, 3 do
				Sfx.melody({ 12, 6 }, 0.12, 0.5)
				task.wait(0.26)
			end
		end)
	end,
	slapped = function(_, push)
		local character = me.Character
		local r = character and character:FindFirstChild("HumanoidRootPart")
		if r and typeof(push) == "Vector3" then
			(r :: BasePart):ApplyImpulse(push * (r :: BasePart).AssemblyMass)
		end
		Sfx.play("hit", 1, 0.8)
		Effects.shake(4)
	end,
	hit = function()
		Sfx.play("hit", 1.3, 0.8)
		Effects.shake(1)
	end,
	place = function(key, place)
		banner(T(key, place), if place == 1 then Ui.YELLOW else Ui.BLUE, nil, if place <= 3 then 50 else 0, function()
			Sfx.melody({ 0, 4, 7, 12 }, 0.08, 0.4)
		end)
	end,
	king = function(key, name, place)
		banner(T(key, name, place), Ui.YELLOW, nil, 90, function()
			Sfx.play("jingle", 1, 0.45)
		end)
	end,
	rankup = function(key, level, gems, golds)
		local tier, stepName = Logic.rankInfo(level)
		local def = Config.RankTiers[tier]
		local sub = "+" .. gems .. " 💎" .. (if golds > 0 then "   " .. T("goldRuns", golds) else "")
		banner(def.icon .. " " .. T(key) .. "  " .. T(def.key) .. " " .. stepName, def.color, sub, if golds > 0 then 140 else 70, fanfare)
		sparkle(def.color, 90)
		Effects.coins(gemPill, 6, "💎")
	end,
	banner = function(key, ...)
		local text = T(key, ...)
		local parts = string.split(text, "\n")
		banner(parts[1], Ui.PURPLE, parts[2], 90, fanfare)
	end,
	event = function(key)
		banner(T(key), Ui.PINK, nil, 40, function()
			Sfx.melody({ 0, 0, 7, 7, 12 }, 0.11, 0.45)
		end)
	end,
}
NotifyEvent.OnClientEvent:Connect(function(kind: string, key: string, ...: any)
	local handler = HANDLERS[kind]
	if handler then
		local args = { ... }
		for i, value in args do
			if type(value) == "number" and value >= 1000 then
				args[i] = F(value)
			end
		end
		handler(key, table.unpack(args))
	end
end)

-- Prompts in the player's language. Own goofs can be sold, other goofs can be stolen.
ProximityPromptService.PromptShown:Connect(function(prompt)
	local owner = prompt:GetAttribute("Owner")
	if owner == nil then
		prompt.ActionText = T("grabAction")
	elseif owner == me.UserId then
		prompt.ActionText = T("sellAction", F(prompt:GetAttribute("Price") :: number))
	else
		prompt.ActionText = T("stealAction")
	end
end)

-- The glove sound comes at once, the hit itself is decided by the server
local function hookTools(container: Instance)
	container.ChildAdded:Connect(function(tool)
		if tool:IsA("Tool") and not tool:GetAttribute("Hooked") then
			tool:SetAttribute("Hooked", true)
			tool.Activated:Connect(function()
				Sfx.play("swing", 1.2, 0.4)
			end)
		end
	end)
end
me.CharacterAdded:Connect(hookTools)
if me.Character then
	hookTools(me.Character)
end

-- Every frame ------------------------------------------------------------------------------------------------
local slow = 0
local lastBeat = 0
RunService.RenderStepped:Connect(function(dt)
	if not state then
		return
	end
	shownCoins += (state.coins - shownCoins) * (1 - math.exp(-10 * dt))
	if math.abs(state.coins - shownCoins) < 1 then
		shownCoins = state.coins
	end
	coinText.Text = "$" .. F(shownCoins)

	-- a guard is close: red edges, heartbeat, faster music
	local p = rootPosition()
	local distance = if p and state.carrying then Effects.nearestAwakeGuard(p) else math.huge
	local fear = math.clamp(1 - distance / 90, 0, 1)
	dangerStroke.Transparency = 1 - fear * (0.55 + 0.25 * math.sin(os.clock() * 12))
	if fear > 0 and os.clock() - lastBeat > 0.55 - fear * 0.3 then
		lastBeat = os.clock()
		Sfx.play("bass", 0.7 + fear * 0.3, 0.3 + fear * 0.4)
	end
	Sfx.musicSpeed(if fear > 0 then 1.2 else 1)

	slow += dt
	if slow > 0.2 then
		slow = 0
		local text, target = step()
		Effects.guide(target)
		if fear > 0 then
			hint.Text = T("run")
			hint.TextColor3 = Ui.RED
		else
			hint.Text = text or (if state.carrying then T("bringHome") else "")
			hint.TextColor3 = Ui.CREAM
		end
		local event = state.event
		local remaining = if event then event.left - (os.clock() - stateAt) else 0
		eventPill.Visible = remaining > 0
		if remaining > 0 then
			eventText.Text = T("eventShort_" .. event.key) .. "  " .. Logic.clock(remaining)
		end
	end
end)

gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(rescale)
rescale()
Sfx.startMusic()
act("hello")
