--!strict
-- World ranking of the week and of all time, the podium statues and last week's winners.
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Logic = require(Shared.Logic)
local World = require(script.Parent.World)

local Boards = {}
export type Row = { id: number, name: string, value: number }

Boards.week = {} :: { Row }
Boards.all = {} :: { Row }
Boards.newChampion = nil :: ((Row) -> ())?

local PREFIX = Config.DataVersion .. "_"
local names: { [number]: string } = {}
local sent: { [string]: number } = {}
local statues: { [number]: { id: number, model: Model? } } = {}
local lastWeek: { week: number, places: { [number]: number } }? = nil

local function open(name: string): any
	local ok, store = pcall(function()
		return DataStoreService:GetOrderedDataStore(PREFIX .. name)
	end)
	return if ok then store else nil
end

local function nameOf(id: number): string
	if names[id] then
		return names[id]
	end
	local player = Players:GetPlayerByUserId(id)
	if player then
		names[id] = player.DisplayName
		return player.DisplayName
	end
	local ok, name = pcall(function()
		return Players:GetNameFromUserIdAsync(id)
	end)
	if ok then
		names[id] = name
		return name
	end
	return "Player"
end

local function top(name: string, count: number): { Row }?
	local store = open(name)
	if not store then
		return nil
	end
	local ok, page = pcall(function()
		return store:GetSortedAsync(false, count):GetCurrentPage()
	end)
	if not ok then
		return nil
	end
	local rows = {}
	for _, entry in page do
		table.insert(rows, { id = tonumber(entry.key) or 0, name = "", value = entry.value })
	end
	return rows
end

function Boards.submit(userId: number, data: any)
	for name, value in { ["Week_" .. data.week.id] = data.week.glory, All = data.glory } do
		local key = name .. userId
		if value > 0 and sent[key] ~= value then
			local store = open(name)
			if store then
				local ok = pcall(function()
					store:SetAsync(tostring(userId), math.floor(value))
				end)
				if ok then
					sent[key] = value
				end
			end
		end
	end
end

-- Final place of a player in last week's ranking, 0 = not in the top 100, nil = unknown right now.
function Boards.lastPlace(userId: number): number?
	local week = Logic.weekId(os.time()) - 1
	if not lastWeek or lastWeek.week ~= week then
		local rows = top("Week_" .. week, 100)
		if not rows then
			return nil
		end
		local places = {}
		for i, row in rows do
			places[row.id] = i
		end
		lastWeek = { week = week, places = places }
	end
	return (lastWeek :: any).places[userId] or 0
end

local function statue(place: number, row: Row?)
	local old = statues[place]
	local spot = World.podium[place]
	spot.name.Text = if row then row.name else "?"
	spot.glory.Text = if row then "🏆 " .. Logic.format(row.value) else ""
	if (old and old.id or 0) == (if row then row.id else 0) then
		return
	end
	if old and old.model then
		old.model:Destroy()
	end
	statues[place] = nil
	if not row then
		return
	end
	statues[place] = { id = row.id, model = nil }
	task.spawn(function()
		local ok, model = pcall(function()
			return Players:CreateHumanoidModelFromUserIdAsync(math.max(1, row.id))
		end)
		local mine = statues[place]
		if not ok or not model then
			if mine and mine.id == row.id then
				statues[place] = nil -- try again at the next refresh
			end
			return
		end
		if not mine or mine.id ~= row.id or mine.model then
			model:Destroy()
			return
		end
		model.Name = "Statue" .. place
		local humanoid = model:FindFirstChildOfClass("Humanoid")
		if humanoid then
			humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		end
		for _, d in model:GetDescendants() do
			if d:IsA("BasePart") then
				d.CanCollide = false
				d.CanTouch = false
				d.CanQuery = false
			elseif d:IsA("LuaSourceContainer") then
				d:Destroy()
			end
		end
		pcall(function()
			model:ScaleTo(if place == 1 then 1.5 else 1.25)
		end)
		local rootPart = model:FindFirstChild("HumanoidRootPart") :: BasePart?
		if rootPart then
			rootPart.Anchored = true
		end
		model.Parent = workspace
		local cf, size = model:GetBoundingBox()
		local pivot = model:GetPivot()
		local bottom = cf.Position.Y - size.Y / 2
		model:PivotTo(spot.cf * CFrame.new(0, pivot.Position.Y - bottom, 0))
		mine.model = model
	end)
end

local function fill(key: string, rows: { Row })
	for i, label in World.boards[key] do
		local row = rows[i]
		label.Text = if row then string.format("#%d  %s  —  %s", i, row.name, Logic.format(row.value)) else "#" .. i .. "  —"
	end
end

-- localRows: the players of this server, used while the world ranking is empty or unavailable.
function Boards.refresh(localWeek: { Row }, localAll: { Row })
	local leader = Boards.week[1]
	local function merge(name: string, rows: { Row }): { Row }
		local world = top(name, 10) or {}
		local seen = {}
		for _, row in world do
			row.name = nameOf(row.id)
			seen[row.id] = row
		end
		for _, row in rows do
			if seen[row.id] then
				seen[row.id].value = math.max(seen[row.id].value, row.value)
			elseif row.value > 0 then
				table.insert(world, row)
			end
		end
		table.sort(world, function(a: Row, b: Row)
			return a.value > b.value
		end)
		while #world > 10 do
			table.remove(world)
		end
		return world
	end
	Boards.week = merge("Week_" .. Logic.weekId(os.time()), localWeek)
	Boards.all = merge("All", localAll)
	fill("week", Boards.week)
	fill("all", Boards.all)
	for place = 1, 3 do
		statue(place, Boards.week[place])
	end
	local now = Boards.week[1]
	if leader and now and leader.id ~= now.id and Boards.newChampion then
		Boards.newChampion(now)
	end
end

return Boards
