--!strict
-- Builds the whole map when the server starts.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")
local CollectionService = game:GetService("CollectionService")
local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Builder = require(Shared.GoofBuilder)

local World = {}
local C3 = Color3.fromRGB
local WHITE, INK = C3(255, 255, 255), C3(30, 30, 45)
local MAT = Enum.Material
local BLOCK, BALL, CYL = Enum.PartType.Block, Enum.PartType.Ball, Enum.PartType.Cylinder
local UP = CFrame.Angles(0, 0, math.rad(90))

export type Base = {
	index: number,
	cf: CFrame, -- centre of the floor, looking at the plaza (-Z)
	color: Color3,
	spawn: SpawnLocation,
	slots: { CFrame },
	folder: Folder,
	collect: Vector3,
	collectText: TextLabel,
	shieldPad: Vector3,
	shieldText: TextLabel,
	shield: Part,
	sign: TextLabel,
}
export type Zone = {
	index: number,
	side: number, -- -1 left of the road, 1 right
	z: number,
	gate: Vector3,
	home: Vector3,
	spots: { Vector3 },
	guard: Model,
}

local root = Instance.new("Folder")
root.Name = "World"

local function part(parent: Instance, name: string, size: Vector3, cf: CFrame, color: Color3, material: Enum.Material?, shape: Enum.PartType?): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Shape = shape or BLOCK
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material or MAT.SmoothPlastic
	p.Anchored = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

-- Decoration never blocks a player.
local function deco(parent: Instance, size: Vector3, cf: CFrame, color: Color3, material: Enum.Material?, shape: Enum.PartType?): Part
	local p = part(parent, "Deco", size, cf, color, material, shape)
	p.CanCollide = false
	p.CanTouch = false
	p.CanQuery = false
	return p
end

local function stroke(t: TextLabel, thickness: number)
	local s = Instance.new("UIStroke")
	s.Thickness = thickness
	s.Color = INK
	s.Parent = t
end

local function text(parent: Instance, props: { [string]: any }): TextLabel
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Size = UDim2.fromScale(1, 1)
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.TextColor3 = WHITE
	for k, v in props do
		(t :: any)[k] = v
	end
	stroke(t, 3)
	t.Parent = parent
	return t
end

local function surface(p: BasePart, face: Enum.NormalId, pixels: number): SurfaceGui
	local g = Instance.new("SurfaceGui")
	g.Face = face
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	g.PixelsPerStud = pixels
	g.LightInfluence = 0
	g.Parent = p
	return g
end

local function floating(adornee: BasePart, size: Vector2, offset: number, distance: number): BillboardGui
	local g = Instance.new("BillboardGui")
	g.Size = UDim2.fromScale(size.X, size.Y)
	g.StudsOffsetWorldSpace = Vector3.new(0, offset, 0)
	g.MaxDistance = distance
	g.LightInfluence = 0
	g.Adornee = adornee
	g.Parent = adornee
	return g
end

-- Light --------------------------------------------------------------------------------
local function light()
	local function effect(class: string, props: { [string]: any })
		local e = Instance.new(class) :: any
		for k, v in props do
			e[k] = v
		end
		e.Parent = Lighting
	end
	effect("Atmosphere", { Density = 0.25, Offset = 0.2, Color = C3(200, 225, 255), Decay = C3(150, 190, 255), Glare = 0, Haze = 1 })
	effect("BloomEffect", { Intensity = 0.35, Size = 24, Threshold = 1.6 })
	effect("ColorCorrectionEffect", { Saturation = 0.18, Contrast = 0.06, Brightness = 0.02 })
	effect("SunRaysEffect", { Intensity = 0.06, Spread = 0.6 })
end

-- Plaza --------------------------------------------------------------------------------
World.podium = {} :: { { cf: CFrame, name: TextLabel, glory: TextLabel } }
World.boards = {} :: { [string]: { TextLabel } }
World.boardTitles = {} :: { [string]: TextLabel }

local function tree(parent: Instance, at: Vector3, scale: number, leaf: Color3)
	deco(parent, Vector3.new(7, 2, 2) * scale, CFrame.new(at + Vector3.new(0, 3.5 * scale, 0)) * UP, C3(140, 95, 60), nil, CYL)
	deco(parent, Vector3.new(8, 8, 8) * scale, CFrame.new(at + Vector3.new(0, 9 * scale, 0)), leaf, nil, BALL)
	deco(parent, Vector3.new(5.5, 5.5, 5.5) * scale, CFrame.new(at + Vector3.new(2.5, 11.5, 1) * scale), leaf:Lerp(WHITE, 0.15), nil, BALL)
end

local function board(parent: Instance, key: string, title: string, cf: CFrame, color: Color3)
	part(parent, "Frame", Vector3.new(25, 21, 1.4), cf * CFrame.new(0, 11.5, 0.3), color)
	local face = part(parent, "Board", Vector3.new(23, 19, 1), cf * CFrame.new(0, 11.5, -0.1), C3(35, 30, 65))
	local g = surface(face, Enum.NormalId.Front, 30)
	World.boardTitles[key] = text(g, { Text = title, Size = UDim2.fromScale(1, 0.14), TextColor3 = C3(255, 220, 90) })
	local rows = {}
	for i = 1, 10 do
		local col = if i == 1 then C3(255, 210, 60) elseif i == 2 then C3(215, 225, 240) elseif i == 3 then C3(230, 150, 90) else WHITE
		rows[i] = text(g, {
			Text = "#" .. i .. "  —",
			Size = UDim2.fromScale(0.92, 0.075),
			Position = UDim2.fromScale(0.04, 0.15 + (i - 1) * 0.083),
			TextColor3 = col,
			TextXAlignment = Enum.TextXAlignment.Left,
		})
	end
	World.boards[key] = rows
end

local function plaza()
	local f = Instance.new("Folder")
	f.Name = "Plaza"
	f.Parent = root
	part(f, "Ground", Vector3.new(900, 4, 1200), CFrame.new(0, -2, 200), C3(120, 215, 105), MAT.Grass)
	part(f, "PlazaRim", Vector3.new(0.5, 116, 116), CFrame.new(0, 0.05, 0) * UP, C3(255, 205, 90), nil, CYL)
	part(f, "PlazaFloor", Vector3.new(0.6, 108, 108), CFrame.new(0, 0.1, 0) * UP, C3(240, 235, 255), nil, CYL)
	for i = 0, 15 do
		local a = i / 16 * math.pi * 2
		local c = Config.BaseColors[i % 8 + 1]
		deco(f, Vector3.new(3, 0.1, 12), CFrame.Angles(0, a, 0) * CFrame.new(0, 0.42, -44), c)
	end

	-- Winners' podium: statues of the best three players stand here.
	local spec = {
		{ x = 0, h = 9, color = C3(255, 205, 50), label = "1" },
		{ x = -11, h = 6, color = C3(205, 220, 235), label = "2" },
		{ x = 11, h = 4, color = C3(215, 135, 75), label = "3" },
	}
	part(f, "PodiumBase", Vector3.new(38, 1, 16), CFrame.new(0, 0.7, 0), C3(110, 80, 200))
	for i, s in spec do
		local block = part(f, "Podium" .. i, Vector3.new(10, s.h, 10), CFrame.new(s.x, 1.2 + s.h / 2, 0), s.color, if i == 1 then MAT.Foil else MAT.SmoothPlastic)
		text(surface(block, Enum.NormalId.Back, 30), { Text = s.label })
		text(surface(block, Enum.NormalId.Front, 30), { Text = s.label })
		local top = 1.2 + s.h
		local g = floating(block, Vector2.new(13, 4.4), s.h / 2 + 12, 260)
		World.podium[i] = {
			cf = CFrame.new(s.x, top, 0) * CFrame.Angles(0, math.pi, 0),
			name = text(g, { Text = "?", Size = UDim2.fromScale(1, 0.55), TextColor3 = s.color:Lerp(WHITE, 0.3) }),
			glory = text(g, { Text = "", Size = UDim2.fromScale(1, 0.4), Position = UDim2.fromScale(0, 0.57) }),
		}
	end

	board(f, "week", "🏆 WEEK", CFrame.new(-15, 0, -40) * CFrame.Angles(0, math.pi, 0), C3(255, 120, 160))
	board(f, "all", "👑 ALL TIME", CFrame.new(15, 0, -40) * CFrame.Angles(0, math.pi, 0), C3(90, 160, 255))

	for _, p in {
		Vector3.new(-40, 0, 52), Vector3.new(40, 0, 52), Vector3.new(-45, 0, -52), Vector3.new(45, 0, -52),
		Vector3.new(-150, 0, -70), Vector3.new(150, 0, -70), Vector3.new(-150, 0, 70), Vector3.new(150, 0, 70), Vector3.new(-150, 0, 0), Vector3.new(150, 0, 0),
	} do
		tree(f, p, 1.3, C3(95, 200, 90))
	end
	local dice = Random.new(7) -- always the same meadow
	for _ = 1, 110 do -- flowers and bushes on the grass
		local x, z = dice:NextNumber(20, 235), dice:NextNumber(-170, 150)
		x = if dice:NextNumber() < 0.5 then -x else x
		local onBase = math.abs(math.abs(x) - 95) < 36 and math.abs(z) < 142
		if not onBase and Vector2.new(x, z).Magnitude > 66 and not (math.abs(x) < 56 and z < -60 and z > -124) then
			local c = Config.BaseColors[dice:NextInteger(1, 8)]
			if dice:NextNumber() < 0.2 then
				deco(f, Vector3.one * 6, CFrame.new(x, 1, z), C3(85, 190, 85), nil, BALL)
				deco(f, Vector3.one * 4.5, CFrame.new(x + 3, 1, z + 1), C3(110, 210, 100), nil, BALL)
			else
				deco(f, Vector3.new(0.25, 1.6, 0.25), CFrame.new(x, 0.8, z), C3(70, 170, 80))
				deco(f, Vector3.new(0.3, 1.7, 1.7), CFrame.new(x, 1.7, z) * UP, c, nil, CYL)
				deco(f, Vector3.one * 0.7, CFrame.new(x, 1.8, z), C3(255, 235, 110), nil, BALL)
			end
		end
	end
	for i = 0, 15 do -- hills around the map
		local a = i / 16 * math.pi * 2
		local size = 170 + i * 37 % 90
		deco(f, Vector3.one * size, CFrame.new(math.sin(a) * 370, -size * 0.28, 230 + math.cos(a) * 500), C3(105, 200, 95):Lerp(C3(150, 225, 120), (i % 3) / 2), MAT.Grass, BALL)
	end
	for _, w in { -- nobody can fall off the edge
		{ Vector3.new(2, 200, 900), Vector3.new(-250, 100, 220) }, { Vector3.new(2, 200, 900), Vector3.new(250, 100, 220) },
		{ Vector3.new(500, 200, 2), Vector3.new(0, 100, -185) }, { Vector3.new(500, 200, 2), Vector3.new(0, 100, 640) },
	} do
		part(f, "Border", w[1], CFrame.new(w[2]), WHITE).Transparency = 1
	end
	for i = 1, 14 do -- clouds
		local a = i / 14 * math.pi * 2
		local at = Vector3.new(math.sin(a) * 330, 120 + (i % 4) * 18, 200 + math.cos(a) * 420)
		for j = -1, 1 do
			local c = deco(f, Vector3.new(44, 22, 26) * (1 - math.abs(j) * 0.25), CFrame.new(at + Vector3.new(j * 24, math.abs(j) * -4, 0)), WHITE, nil, BALL)
			c.CastShadow = false
			c.Size = Vector3.one * (30 - math.abs(j) * 8)
		end
	end
end

-- Bases ---------------------------------------------------------------------------------
World.bases = {} :: { Base }
World.BaseHalf = Vector2.new(28, 27) -- half width (along the plaza) and half depth

local function pad(parent: Instance, at: CFrame, color: Color3, label: string): (Vector3, TextLabel)
	local p = part(parent, "Pad", Vector3.new(0.5, 8, 8), at * CFrame.new(0, 0.6, 0) * UP, color, MAT.Neon, CYL)
	part(parent, "PadRim", Vector3.new(0.5, 9.4, 9.4), at * CFrame.new(0, 0.45, 0) * UP, WHITE, nil, CYL)
	return p.Position, text(floating(p, Vector2.new(11, 3.2), 4.5, 110), { Text = label })
end

local function base(index: number)
	local side = if index <= 4 then -1 else 1
	local z = -105 + ((index - 1) % 4) * 70
	-- -Z of the frame looks at the plaza
	local cf = CFrame.lookAt(Vector3.new(side * 95, 0, z), Vector3.new(0, 0, z))
	local color = Config.BaseColors[index]
	local w, d = World.BaseHalf.X, World.BaseHalf.Y
	local f = Instance.new("Folder")
	f.Name = "Base" .. index
	f.Parent = root

	part(f, "Floor", Vector3.new(w * 2, 0.8, d * 2), cf * CFrame.new(0, 0, 0), color:Lerp(WHITE, 0.55))
	part(f, "Carpet", Vector3.new(9, 0.2, d * 2 + 8), cf * CFrame.new(0, 0.45, -4), color)
	local dark = color:Lerp(INK, 0.12)
	part(f, "Back", Vector3.new(w * 2, 13, 2), cf * CFrame.new(0, 6.5, d), dark)
	for _, s in { -1, 1 } do
		part(f, "Side", Vector3.new(2, 8, d * 2), cf * CFrame.new(s * w, 4, 0), dark)
		part(f, "Front", Vector3.new(w - 9, 5, 2), cf * CFrame.new(s * (w + 9) / 2, 2.5, -d), dark)
		part(f, "Tower", Vector3.new(4.5, 14, 4.5), cf * CFrame.new(s * w, 7, -d), color)
		deco(f, Vector3.new(5, 5, 5), cf * CFrame.new(s * w, 16, -d), C3(255, 215, 70), MAT.Foil, BALL)
	end
	local arch = part(f, "Sign", Vector3.new(30, 6, 1.5), cf * CFrame.new(0, 16, -d), INK)
	part(f, "SignRim", Vector3.new(31.5, 7.5, 1), cf * CFrame.new(0, 16, -d + 0.4), color)
	for _, s in { -1, 1 } do
		part(f, "Post", Vector3.new(1.5, 13, 1.5), cf * CFrame.new(s * 13, 6.5, -d + 0.2), WHITE)
	end
	local sign = text(surface(arch, Enum.NormalId.Front, 25), { Text = "…" })

	-- Four columns of five pedestals, the middle stays free.
	local slots = {}
	for row = 0, 4 do
		for _, x in { -11, 11, -21, 21 } do
			local at = cf * CFrame.new(x, 0, -17 + row * 9.2)
			part(f, "Pedestal", Vector3.new(1.4, 6, 6), at * CFrame.new(0, 0.9, 0) * UP, color:Lerp(WHITE, 0.25), nil, CYL)
			-- goofs look at the carpet
			table.insert(slots, at * CFrame.new(0, 1.6, 0) * CFrame.Angles(0, if x < 0 then -math.pi / 2 else math.pi / 2, 0))
		end
	end

	local collect, collectText = pad(f, cf * CFrame.new(0, 0, -19), C3(90, 230, 110), "$0")
	local shieldPad, shieldText = pad(f, cf * CFrame.new(0, 0, 21), C3(170, 110, 255), "🛡️")

	local shield = part(f, "Shield", Vector3.new(w * 2 + 4, 24, d * 2 + 4), cf * CFrame.new(0, 11, 0), C3(130, 190, 255), MAT.ForceField)
	shield.CanCollide = false
	shield.CanTouch = false
	shield.CanQuery = false
	shield.CastShadow = false
	shield.Transparency = 1

	local spawn = Instance.new("SpawnLocation")
	spawn.Name = "Spawn"
	spawn.Size = Vector3.new(8, 0.4, 8)
	spawn.CFrame = cf * CFrame.new(0, 0.6, 6)
	spawn.Anchored = true
	spawn.Neutral = true
	spawn.Duration = 0
	spawn.Color = color
	spawn.Material = MAT.SmoothPlastic
	spawn.Transparency = 0.5
	spawn.CanCollide = false
	spawn.Parent = f

	local goofs = Instance.new("Folder")
	goofs.Name = "Goofs"
	goofs.Parent = f

	World.bases[index] = {
		index = index, cf = cf, color = color, spawn = spawn, slots = slots, folder = goofs,
		collect = collect, collectText = collectText, shieldPad = shieldPad, shieldText = shieldText,
		shield = shield, sign = sign,
	}
end

function World.inBase(b: Base, position: Vector3): boolean
	local p = b.cf:PointToObjectSpace(position)
	return math.abs(p.X) <= World.BaseHalf.X and math.abs(p.Z) <= World.BaseHalf.Y and p.Y > -4 and p.Y < 40
end

-- Gym -----------------------------------------------------------------------------------
World.treadmills = {} :: { Vector3 }

local function gym()
	local f = Instance.new("Folder")
	f.Name = "Gym"
	f.Parent = root
	part(f, "Floor", Vector3.new(100, 0.8, 44), CFrame.new(0, 0, -95), C3(255, 150, 80))
	part(f, "Path", Vector3.new(16, 0.5, 26), CFrame.new(0, 0, -62), C3(255, 205, 90))
	part(f, "Wall", Vector3.new(100, 16, 2), CFrame.new(0, 8, -117), C3(235, 95, 70))
	local sign = part(f, "Sign", Vector3.new(50, 9, 1), CFrame.new(0, 21, -117) * CFrame.Angles(0, math.pi, 0), INK)
	text(surface(sign, Enum.NormalId.Front, 20), { Text = "💪 SPEED GYM 💪", TextColor3 = C3(255, 220, 90) })
	for i = 1, 8 do
		local x = -42 + (i - 1) * 12
		local at = CFrame.new(x, 0, -98)
		local c = Config.BaseColors[i]
		part(f, "Frame", Vector3.new(9, 1.2, 16), at * CFrame.new(0, 0.8, 0), INK)
		local belt = part(f, "Belt", Vector3.new(7, 0.3, 15), at * CFrame.new(0, 1.5, 0), C3(70, 75, 95))
		CollectionService:AddTag(belt, "Belt")
		for _, s in { -1, 1 } do
			part(f, "Rail", Vector3.new(0.7, 5, 0.7), at * CFrame.new(s * 4, 3.8, -6.5), c)
		end
		part(f, "Screen", Vector3.new(8.7, 2.6, 0.7), at * CFrame.new(0, 7, -6.5), c)
		table.insert(World.treadmills, Vector3.new(x, 1.5, -98))
	end
end

function World.onTreadmill(position: Vector3): boolean
	for _, t in World.treadmills do
		if math.abs(position.X - t.X) < 4.2 and math.abs(position.Z - t.Z) < 7.6 and math.abs(position.Y - t.Y) < 9 then
			return true
		end
	end
	return false
end

-- Zones ---------------------------------------------------------------------------------
World.zones = {} :: { Zone }

-- at(x, z): x = distance from the road, z = sideways. Props stay near the walls.
type At = (number, number, number) -> CFrame
local DECOR: { [string]: (Folder, At, any) -> () } = {
	bakery = function(f, at, _)
		for i = 0, 5 do -- candy canes
			local cf = at(14 + i * 22, 0, 58)
			for k = 0, 5 do
				deco(f, Vector3.new(2, 2, 2), cf * CFrame.new(0, 1 + k * 2, 0) * UP, if k % 2 == 0 then C3(255, 70, 90) else WHITE, nil, CYL)
			end
			deco(f, Vector3.new(4, 2, 2), cf * CFrame.new(1, 12.5, 0), C3(255, 70, 90), nil, CYL)
		end
		for i = 0, 4 do -- lollipops
			local cf = at(20 + i * 24, 0, -58)
			deco(f, Vector3.new(0.9, 11, 0.9), cf * CFrame.new(0, 5.5, 0), WHITE)
			deco(f, Vector3.new(1.6, 9, 9), cf * CFrame.new(0, 13, 0) * CFrame.Angles(0, math.pi / 2, 0), Config.BaseColors[i + 1], nil, CYL)
			deco(f, Vector3.new(1.8, 5, 5), cf * CFrame.new(0, 13, 0) * CFrame.Angles(0, math.pi / 2, 0), WHITE, nil, CYL)
		end
		-- giant cake at the back
		local cake = at(121, 0, 0)
		for k, c in { C3(255, 240, 220), C3(255, 150, 190), C3(255, 240, 220) } do
			deco(f, Vector3.new(6, 26 - k * 5, 26 - k * 5) , cake * CFrame.new(0, k * 6 - 3, 0) * UP, c, nil, CYL)
		end
		deco(f, Vector3.new(5, 5, 5), cake * CFrame.new(0, 20, 0), C3(230, 30, 60), nil, BALL)
	end,
	pirate = function(f, at, _)
		for i = 0, 5 do -- palms
			local cf = at(16 + i * 21, 0, if i % 2 == 0 then 58 else -58)
			for k = 0, 4 do
				deco(f, Vector3.new(3, 2, 2), cf * CFrame.new(k * 0.35, 1.5 + k * 2.7, 0) * UP, C3(165, 115, 70), nil, CYL)
			end
			for k = 0, 5 do
				deco(f, Vector3.new(2.2, 0.5, 8), cf * CFrame.new(1.7, 14.5, 0) * CFrame.Angles(0, k / 6 * math.pi * 2, 0) * CFrame.Angles(-0.35, 0, 0) * CFrame.new(0, 0, -4), C3(70, 200, 90))
			end
		end
		deco(f, Vector3.new(24, 0.3, 128), at(118, 0.5, 0), C3(60, 190, 235))
		local ship = at(121, 0, 0) -- pirate ship
		deco(f, Vector3.new(12, 8, 36), ship * CFrame.new(0, 5, 0), C3(150, 95, 55))
		deco(f, Vector3.new(14, 2, 38), ship * CFrame.new(0, 9.5, 0), C3(110, 65, 40))
		for _, z in { -10, 8 } do
			deco(f, Vector3.new(1.6, 32, 1.6), ship * CFrame.new(0, 24, z), C3(110, 65, 40))
			deco(f, Vector3.new(1, 15, 17), ship * CFrame.new(0, 28, z), WHITE)
		end
		deco(f, Vector3.new(0.6, 5, 7), ship * CFrame.new(0, 41, 12), INK)
	end,
	pyramid = function(f, at, _)
		for _, p in { { 118, 0, 44 }, { 124, 44, 24 }, { 124, -44, 24 } } do
			for k = 0, 6 do
				local s = p[3] * (1 - k / 7)
				deco(f, Vector3.new(s, p[3] / 9, s), at(p[1], p[3] / 9 * (k + 0.5), p[2]), C3(240, 195, 105):Lerp(C3(255, 230, 160), k / 7), MAT.Sand)
			end
		end
		for i = 0, 4 do -- columns and cacti
			local cf = at(16 + i * 20, 0, 58)
			deco(f, Vector3.new(13, 4, 4), cf * CFrame.new(0, 6.5, 0) * UP, C3(250, 225, 170), nil, CYL)
			deco(f, Vector3.new(6, 1.5, 6), cf * CFrame.new(0, 13.5, 0), C3(60, 110, 220))
			local ca = at(16 + i * 20, 0, -58)
			deco(f, Vector3.new(2.4, 10, 2.4), ca * CFrame.new(0, 5, 0), C3(75, 185, 90))
			deco(f, Vector3.new(4, 1.8, 1.8), ca * CFrame.new(2, 5, 0), C3(75, 185, 90))
			deco(f, Vector3.new(1.8, 4, 1.8), ca * CFrame.new(3.4, 6.5, 0), C3(75, 185, 90))
		end
	end,
	ice = function(f, at, _)
		for i = 0, 11 do -- crystals
			local cf = at(12 + (i % 6) * 21, 0, if i < 6 then 57 else -57)
			for k = -1, 1 do
				local h = 13 - math.abs(k) * 5 + (i * 5 % 4)
				local c = deco(f, Vector3.new(2.6, h, 2.6), cf * CFrame.new(k * 2.6, h / 2 - 0.5, 0) * CFrame.Angles(0, k + i, -k * 0.25), C3(130, 215, 255), MAT.Glass)
				c.Transparency = 0.15
			end
		end
		local castle = at(121, 0, 0)
		deco(f, Vector3.new(12, 20, 28), castle * CFrame.new(0, 10, 0), C3(190, 230, 255))
		deco(f, Vector3.new(0.6, 11, 9), castle * CFrame.new(-6.2, 5.5, 0), C3(70, 130, 220))
		deco(f, Vector3.new(0.6, 11, 9), castle * CFrame.new(6.2, 5.5, 0), C3(70, 130, 220))
		for _, z in { -13, 13 } do
			deco(f, Vector3.new(30, 11, 11), castle * CFrame.new(0, 15, z) * UP, C3(215, 242, 255), nil, CYL)
			for k = 0, 4 do
				local s = 13 - k * 2.6
				deco(f, Vector3.new(2.5, s, s), castle * CFrame.new(0, 31 + k * 2.4, z) * UP, C3(80, 150, 255), nil, CYL)
			end
		end
	end,
	volcano = function(f, at, _)
		local v = at(120, 0, 0)
		for k = 0, 8 do
			local s = 40 - k * 3
			deco(f, Vector3.new(4.5, s, s), v * CFrame.new(0, k * 4.4 + 2, 0) * UP, C3(85, 58, 60):Lerp(C3(130, 75, 65), k / 8), MAT.Slate, CYL)
		end
		deco(f, Vector3.new(1, 14, 14), v * CFrame.new(0, 39.6, 0) * UP, C3(255, 120, 30), MAT.Neon, CYL)
		for i = 0, 5 do
			deco(f, Vector3.new(0.3, 11 + i % 3 * 3, 11 + i % 3 * 3), at(18 + i * 16, 0.45, if i % 2 == 0 then 56 else -56) * UP, C3(255, 105, 30), MAT.Neon, CYL)
			local cf = at(26 + i * 16, 0, if i % 2 == 0 then -58 else 58)
			deco(f, Vector3.new(6, 9, 6), cf * CFrame.new(0, 2, 0) * CFrame.Angles(0.4, i, 0.3), C3(65, 45, 50), MAT.Slate)
		end
	end,
	space = function(f, at, _)
		for i = 0, 5 do -- planets on the sides
			local cf = at(16 + i * 21, 14 + i % 3 * 4, if i % 2 == 0 then 59 else -59)
			local s = 8 + i % 3 * 2
			deco(f, Vector3.new(s, s, s), cf, Config.BaseColors[i + 1], nil, BALL)
			if i % 2 == 0 then
				deco(f, Vector3.new(0.4, s * 1.8, s * 1.8), cf * UP * CFrame.Angles(0, 0.4, 0), C3(255, 235, 180), nil, CYL)
			end
			deco(f, Vector3.new(1, 1, 1) * 2, at(24 + i * 18, 3, if i % 2 == 0 then -56 else 56), C3(255, 255, 160), MAT.Neon, BALL)
		end
		local r = at(121, 0, 0) -- rocket
		deco(f, Vector3.new(30, 12, 12), r * CFrame.new(0, 21, 0) * UP, C3(240, 240, 250), nil, CYL)
		for k = 0, 4 do
			local s = 12 - k * 2.4
			deco(f, Vector3.new(2.6, s, s), r * CFrame.new(0, 37 + k * 2.5, 0) * UP, C3(255, 80, 90), nil, CYL)
		end
		deco(f, Vector3.new(6, 6, 6), r * CFrame.new(-4.5, 26, 0), C3(90, 200, 255), nil, BALL)
		deco(f, Vector3.new(6, 6, 6), r * CFrame.new(4.5, 26, 0), C3(90, 200, 255), nil, BALL)
		for k = 0, 3 do
			deco(f, Vector3.new(1.5, 12, 7), r * CFrame.Angles(0, k * math.pi / 2, 0) * CFrame.new(0, 7, -8), C3(255, 80, 90))
		end
	end,
}

local function zone(index: number)
	local def = Config.Zones[index]
	local k = Config.Zone
	local side = if index % 2 == 1 then -1 else 1
	local z = k.firstZ + math.floor((index - 1) / 2) * k.stepZ
	local f = Instance.new("Folder")
	f.Name = "Zone" .. index
	f.Parent = root
	local function at(x: number, y: number, dz: number): CFrame
		return CFrame.new(side * (k.roadHalf + x), y, z + dz)
	end

	part(f, "Floor", Vector3.new(k.half * 2, 0.8, k.half * 2), at(k.half, 0, 0), def.color)
	for i = 0, 5 do -- checker pattern
		for j = 0, 5 do
			if (i + j) % 2 == 0 then
				deco(f, Vector3.new(21, 0.1, 21), at(12.5 + i * 21, 0.42, -52.5 + j * 21), def.color:Lerp(WHITE, 0.18))
			end
		end
	end
	local wall = def.accent
	part(f, "Wall", Vector3.new(2, 10, k.half * 2), at(k.half * 2, 5, 0), wall)
	for _, s in { -1, 1 } do
		part(f, "Wall", Vector3.new(k.half * 2, 10, 2), at(k.half, 5, s * k.half), wall)
		local len = k.half - k.gateHalf
		part(f, "Wall", Vector3.new(2, 10, len), at(0, 5, s * (k.gateHalf + len / 2)), wall)
		part(f, "GatePost", Vector3.new(4, 20, 4), at(0, 10, s * k.gateHalf), WHITE)
		deco(f, Vector3.new(6, 6, 6), at(0, 22, s * k.gateHalf), wall, MAT.Neon, BALL)
	end
	DECOR[def.key](f, at, def)

	-- Gate sign, readable from the road. The client fills in the text.
	local sign = part(f, "GateSign", Vector3.new(40, 9, 1.5), CFrame.lookAt(at(0, 19, 0).Position, Vector3.new(0, 19, z)), INK)
	part(f, "GateRim", Vector3.new(41.5, 10.5, 1), sign.CFrame * CFrame.new(0, 0, 0.4), wall)
	local g = surface(sign, Enum.NormalId.Front, 20)
	text(g, { Name = "Title", Size = UDim2.fromScale(1, 0.55), TextColor3 = wall:Lerp(WHITE, 0.45), Text = def.key })
	text(g, { Name = "Info", Size = UDim2.fromScale(1, 0.4), Position = UDim2.fromScale(0, 0.57), Text = "" })
	local far = floating(sign, Vector2.new(24, 6), 13 + (index % 2) * 5, 420)
	far.Name = "Far"
	text(far, { Name = "Title", Text = def.key, TextColor3 = wall:Lerp(WHITE, 0.35) })
	sign:SetAttribute("Zone", index)
	CollectionService:AddTag(sign, "GateSign")

	local home = at(k.guardHome.X, 0.4, k.guardHome.Y).Position
	local guard = Builder.guard(index, CFrame.lookAt(home + Vector3.new(0, Builder.GuardLift, 0), Vector3.new(0, home.Y + Builder.GuardLift, z)))
	guard:SetAttribute("Pos", home)
	guard:SetAttribute("Awake", false)
	guard:SetAttribute("Zone", index)
	guard.Parent = f
	CollectionService:AddTag(guard, "Guard")

	local spots = {}
	for i, s in k.spots do
		local p = at(s.X, 0.4, s.Y).Position
		spots[i] = p
		deco(f, Vector3.new(0.3, 9, 9), CFrame.new(p) * UP, wall:Lerp(WHITE, 0.5), nil, CYL)
	end
	World.zones[index] = { index = index, side = side, z = z, gate = at(-6, 3, 0).Position, home = home, spots = spots, guard = guard }
end

function World.inZone(z: Zone, position: Vector3): boolean
	local x = position.X * z.side - Config.Zone.roadHalf
	return x > 0 and x < Config.Zone.half * 2 and math.abs(position.Z - z.z) < Config.Zone.half
end

local function road()
	local f = Instance.new("Folder")
	f.Name = "Road"
	f.Parent = root
	local first, last = 52, Config.Zone.firstZ + 2 * Config.Zone.stepZ + Config.Zone.half
	part(f, "Road", Vector3.new(Config.Zone.roadHalf * 2, 0.6, last - first), CFrame.new(0, 0, (first + last) / 2), C3(120, 105, 190))
	for _, s in { -1, 1 } do
		part(f, "Curb", Vector3.new(1, 0.9, last - first), CFrame.new(s * (Config.Zone.roadHalf - 0.5), 0, (first + last) / 2), C3(255, 215, 90))
	end
	for z = first + 10, last - 8, 16 do
		deco(f, Vector3.new(1.4, 0.1, 7), CFrame.new(0, 0.32, z), WHITE)
	end
	for i = 0, 2 do -- lamps between the zones
		for _, s in { -1, 1 } do
			local at = CFrame.new(s * 11, 0, 160 + i * 150)
			deco(f, Vector3.new(1, 13, 1), at * CFrame.new(0, 6.5, 0), INK)
			deco(f, Vector3.new(3.5, 3.5, 3.5), at * CFrame.new(0, 14, 0), C3(255, 240, 150), MAT.Neon, BALL)
		end
	end
	local stop = part(f, "End", Vector3.new(30, 12, 2), CFrame.new(0, 6, last), C3(255, 120, 160))
	text(surface(stop, Enum.NormalId.Front, 20), { Text = "MORE ZONES SOON 👀" })
end

function World.build()
	light()
	plaza()
	road()
	gym()
	for i = 1, Config.MaxPlayers do
		base(i)
	end
	for i = 1, #Config.Zones do
		zone(i)
	end
	root.Parent = workspace
end

return World
