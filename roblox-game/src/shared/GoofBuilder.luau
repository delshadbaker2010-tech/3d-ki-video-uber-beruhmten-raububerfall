--!strict
-- Builds every goof (and the guards) out of simple parts, no meshes or uploads needed.
-- The front of a model is -Z. PrimaryPart is the invisible root in the centre of the body.
local Config = require(script.Parent.Config)
local Logic = require(script.Parent.Logic)

local Builder = {}
local C3 = Color3.fromRGB
local WHITE, BLACK = C3(255, 255, 255), C3(25, 25, 35)
local TIER_SCALE = { 1.3, 1.45, 1.6, 1.8 }

local BODY: { [string]: Vector3 } = {
	block = Vector3.new(2.6, 2.6, 2.2),
	ball = Vector3.new(2.9, 2.9, 2.9),
	tall = Vector3.new(2, 3.6, 2),
	wide = Vector3.new(3.6, 2.2, 2.4),
}

type Ctx = { model: Model, root: BasePart, scale: number, weld: boolean }

local function add(ctx: Ctx, name: string, shape: Enum.PartType, size: Vector3, cf: CFrame, color: Color3): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Shape = shape
	p.Size = size * ctx.scale
	p.Color = color
	p.Material = Enum.Material.SmoothPlastic
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.Massless = true
	p.CastShadow = false
	p.Anchored = not ctx.weld
	p.CFrame = ctx.root.CFrame * (CFrame.new(cf.Position * ctx.scale) * cf.Rotation)
	p.Parent = ctx.model
	if ctx.weld then
		local w = Instance.new("WeldConstraint")
		w.Part0 = ctx.root
		w.Part1 = p
		w.Parent = p
	end
	return p
end

local BLOCK, BALL, CYL, WEDGE = Enum.PartType.Block, Enum.PartType.Ball, Enum.PartType.Cylinder, Enum.PartType.Wedge
local UP = CFrame.Angles(0, 0, math.rad(90)) -- turns a cylinder upright

local EXTRAS: { [string]: (Ctx, Vector3, Color3) -> () } = {
	butter = function(c: Ctx, b: Vector3, col: Color3)
		add(c, "Extra", BLOCK, Vector3.new(b.X * 1.12, 0.5, b.Z * 1.12), CFrame.new(0, b.Y / 2, 0), col)
		add(c, "Extra", BLOCK, Vector3.new(0.9, 0.35, 0.9), CFrame.new(0.2, b.Y / 2 + 0.4, 0) * CFrame.Angles(0, 0.4, 0), C3(255, 235, 110))
	end,
	cherry = function(c: Ctx, b: Vector3, col: Color3)
		add(c, "Extra", BALL, Vector3.new(2.3, 2.3, 2.3), CFrame.new(0, b.Y / 2 - 0.5, 0.1), col)
		add(c, "Extra", BALL, Vector3.new(0.9, 0.9, 0.9), CFrame.new(0, b.Y / 2 + 0.95, 0), C3(230, 30, 60))
	end,
	tophat = function(c: Ctx, b: Vector3, col: Color3)
		add(c, "Extra", CYL, Vector3.new(0.25, 2.5, 2.5), CFrame.new(0, b.Y / 2 + 0.1, 0) * UP, col)
		add(c, "Extra", CYL, Vector3.new(1.5, 1.6, 1.6), CFrame.new(0, b.Y / 2 + 0.9, 0) * UP, col)
		add(c, "Extra", CYL, Vector3.new(0.3, 1.7, 1.7), CFrame.new(0, b.Y / 2 + 0.45, 0) * UP, C3(230, 50, 70))
	end,
	crown = function(c: Ctx, b: Vector3, col: Color3)
		add(c, "Extra", CYL, Vector3.new(0.6, 1.9, 1.9), CFrame.new(0, b.Y / 2 + 0.2, 0) * UP, col)
		for i = 0, 4 do
			local a = i / 5 * math.pi * 2
			add(c, "Extra", BLOCK, Vector3.new(0.4, 0.8, 0.4), CFrame.new(math.sin(a) * 0.75, b.Y / 2 + 0.8, math.cos(a) * 0.75) * CFrame.Angles(0, a, 0), col)
			add(c, "Extra", BALL, Vector3.new(0.35, 0.35, 0.35), CFrame.new(math.sin(a) * 0.75, b.Y / 2 + 1.3, math.cos(a) * 0.75), C3(255, 60, 90))
		end
	end,
	leaf = function(c: Ctx, b: Vector3, col: Color3)
		for i = 0, 3 do
			add(c, "Extra", BLOCK, Vector3.new(0.7, 0.2, 1.9), CFrame.new(0, b.Y / 2 + 0.15, 0) * CFrame.Angles(0, i * math.pi / 2, 0) * CFrame.Angles(0.45, 0, 0) * CFrame.new(0, 0, -0.9), col)
		end
	end,
	claws = function(c: Ctx, b: Vector3, col: Color3)
		for _, s in { -1, 1 } do
			add(c, "Extra", BALL, Vector3.new(1.3, 1.3, 1.3), CFrame.new(s * (b.X / 2 + 0.6), 0.5, -0.7), col)
			add(c, "Extra", BLOCK, Vector3.new(0.3, 0.9, 0.4), CFrame.new(s * (b.X / 2 + 0.4), 1.3, -0.7) * CFrame.Angles(0, 0, s * 0.4), col)
			add(c, "Extra", BLOCK, Vector3.new(0.3, 0.9, 0.4), CFrame.new(s * (b.X / 2 + 0.9), 1.3, -0.7) * CFrame.Angles(0, 0, -s * 0.4), col)
		end
	end,
	tentacles = function(c: Ctx, b: Vector3, col: Color3)
		for i = 0, 5 do
			local a = i / 6 * math.pi * 2
			add(c, "Extra", BALL, Vector3.new(0.9, 0.9, 0.9), CFrame.new(math.sin(a) * 1.3, -b.Y / 2 + 0.1, math.cos(a) * 1.3), col)
		end
	end,
	fin = function(c: Ctx, b: Vector3, col: Color3)
		add(c, "Extra", WEDGE, Vector3.new(0.4, 1.7, 1.5), CFrame.new(0, b.Y / 2 + 0.5, 0.5), C3(70, 120, 175))
		add(c, "Extra", BLOCK, Vector3.new(b.X * 0.75, b.Y * 0.45, 0.2), CFrame.new(0, -b.Y * 0.25, -b.Z / 2), col)
	end,
	bow = function(c: Ctx, b: Vector3, col: Color3)
		for _, s in { -1, 1 } do
			add(c, "Extra", BLOCK, Vector3.new(1.1, 0.9, 0.4), CFrame.new(s * 0.65, b.Y / 2 + 0.4, 0) * CFrame.Angles(0, 0, s * 0.35), col)
		end
		add(c, "Extra", BALL, Vector3.new(0.6, 0.6, 0.6), CFrame.new(0, b.Y / 2 + 0.4, 0), col)
	end,
	arms = function(c: Ctx, b: Vector3, col: Color3)
		for _, s in { -1, 1 } do
			add(c, "Body2", BLOCK, Vector3.new(1.1, 0.6, 0.6), CFrame.new(s * (b.X / 2 + 0.4), 0.1 + s * 0.3, 0), C3(80, 190, 90))
			add(c, "Body2", BLOCK, Vector3.new(0.6, 1.3, 0.6), CFrame.new(s * (b.X / 2 + 0.8), 0.6 + s * 0.3, 0), C3(80, 190, 90))
		end
		add(c, "Extra", BALL, Vector3.new(1, 1, 1), CFrame.new(0.3, b.Y / 2 + 0.2, 0), col)
	end,
	bands = function(c: Ctx, b: Vector3, col: Color3)
		for i = 0, 3 do
			add(c, "Extra", BLOCK, Vector3.new(b.X * 1.06, 0.22, b.Z * 1.06), CFrame.new(0, -b.Y / 2 + 0.5 + i * 0.95, 0) * CFrame.Angles(0, 0, if i % 2 == 0 then 0.12 else -0.12), if i == 3 then col else C3(205, 195, 165))
		end
	end,
	nemes = function(c: Ctx, b: Vector3, col: Color3)
		add(c, "Extra", BLOCK, Vector3.new(b.X * 1.25, 0.7, b.Z * 1.2), CFrame.new(0, b.Y / 2 + 0.15, 0.1), col)
		for _, s in { -1, 1 } do
			add(c, "Extra", BLOCK, Vector3.new(0.6, 2.2, 1), CFrame.new(s * (b.X / 2 + 0.25), 0.1, 0.2) * CFrame.Angles(0, 0, s * 0.15), col)
		end
		add(c, "Extra", BALL, Vector3.new(0.7, 0.7, 0.7), CFrame.new(0, b.Y / 2 + 0.3, -b.Z / 2 - 0.1), C3(255, 70, 70))
	end,
	earmuffs = function(c: Ctx, b: Vector3, col: Color3)
		for _, s in { -1, 1 } do
			add(c, "Extra", BALL, Vector3.new(1.1, 1.1, 1.1), CFrame.new(s * b.X / 2, 0.3, 0), C3(255, 90, 120))
		end
		add(c, "Extra", BLOCK, Vector3.new(b.X * 1.1, 0.3, 0.5), CFrame.new(0, b.Y / 2 + 0.12, 0), col)
	end,
	beak = function(c: Ctx, b: Vector3, col: Color3)
		add(c, "Extra", BLOCK, Vector3.new(0.8, 0.4, 0.8), CFrame.new(0, -0.1, -b.Z / 2 - 0.25), col)
		add(c, "Extra", BALL, Vector3.new(2.3, 2.3, 2.3), CFrame.new(0, -0.35, -0.42), WHITE)
	end,
	horns = function(c: Ctx, b: Vector3, col: Color3)
		for _, s in { -1, 1 } do
			add(c, "Extra", BLOCK, Vector3.new(0.5, 1, 0.5), CFrame.new(s * b.X * 0.36, b.Y / 2 + 0.3, 0) * CFrame.Angles(0, 0, -s * 0.4), col)
			add(c, "Extra", BLOCK, Vector3.new(0.35, 0.7, 0.35), CFrame.new(s * (b.X * 0.36 + 0.28), b.Y / 2 + 0.95, 0) * CFrame.Angles(0, 0, s * 0.3), col)
		end
	end,
	wings = function(c: Ctx, b: Vector3, col: Color3)
		for _, s in { -1, 1 } do
			for i = 0, 2 do
				add(c, "Extra", BLOCK, Vector3.new(1.7 - i * 0.35, 0.45, 0.25), CFrame.new(s * (b.X / 2 + 0.7), 0.75 - i * 0.5, 0.5) * CFrame.Angles(0, s * 0.3, s * (0.55 - i * 0.2)), col)
			end
		end
		add(c, "Extra", BLOCK, Vector3.new(0.4, 0.9, 0.4), CFrame.new(0, b.Y / 2 + 0.3, 0) * CFrame.Angles(0.3, 0, 0), col)
	end,
	flame = function(c: Ctx, b: Vector3, col: Color3)
		add(c, "Extra", BALL, Vector3.new(1.5, 1.5, 1.5), CFrame.new(0, b.Y / 2 + 0.1, 0), col)
		add(c, "Extra", BALL, Vector3.new(0.95, 0.95, 0.95), CFrame.new(0.15, b.Y / 2 + 0.95, 0), C3(255, 160, 40))
		add(c, "Extra", BALL, Vector3.new(0.5, 0.5, 0.5), CFrame.new(-0.05, b.Y / 2 + 1.55, 0), C3(255, 90, 40))
	end,
	spikes = function(c: Ctx, b: Vector3, col: Color3)
		for i = -1, 1 do
			add(c, "Extra", BLOCK, Vector3.new(0.8, 0.8, 0.8), CFrame.new(i * 1.05, b.Y / 2 + 0.1, 0) * CFrame.Angles(0, 0, math.pi / 4), col)
		end
	end,
	antenna = function(c: Ctx, b: Vector3, col: Color3)
		for _, s in { -1, 1 } do
			add(c, "Extra", BLOCK, Vector3.new(0.18, 1.1, 0.18), CFrame.new(s * 0.6, b.Y / 2 + 0.4, 0) * CFrame.Angles(0, 0, -s * 0.3), BLACK)
			add(c, "Extra", BALL, Vector3.new(0.6, 0.6, 0.6), CFrame.new(s * 0.78, b.Y / 2 + 1, 0), col)
		end
	end,
	ring = function(c: Ctx, b: Vector3, col: Color3)
		for i = 0, 11 do
			local a = i / 12 * math.pi * 2
			add(c, "Extra", BLOCK, Vector3.new(1.15, 0.18, 0.55), CFrame.Angles(0.35, 0, 0.2) * CFrame.new(math.sin(a) * 2.1, -0.2, math.cos(a) * 2.1) * CFrame.Angles(0, a, 0), col)
		end
	end,
}

local function newRoot(model: Model, size: Vector3, cf: CFrame, weld: boolean): Part
	local root = Instance.new("Part")
	root.Name = "Root"
	root.Size = size
	root.CFrame = cf
	root.Transparency = 1
	root.CanCollide = false
	root.CanTouch = false
	root.CanQuery = false
	root.Massless = true
	root.Anchored = not weld
	root.Parent = model
	model.PrimaryPart = root
	return root
end

local function face(ctx: Ctx, body: Vector3, eyeY: number)
	local z = -body.Z / 2
	for _, s in { -1, 1 } do
		add(ctx, "Eye", BALL, Vector3.new(0.85, 0.85, 0.85), CFrame.new(s * 0.52, eyeY, z + 0.05), WHITE)
		add(ctx, "Pupil", BALL, Vector3.new(0.42, 0.42, 0.42), CFrame.new(s * 0.46, eyeY, z - 0.27), BLACK)
	end
	add(ctx, "Mouth", BLOCK, Vector3.new(0.85, 0.2, 0.2), CFrame.new(0, eyeY - 0.75, z - 0.02), BLACK)
	add(ctx, "Mouth", BLOCK, Vector3.new(0.2, 0.3, 0.2), CFrame.new(-0.45, eyeY - 0.64, z - 0.02), BLACK)
	add(ctx, "Mouth", BLOCK, Vector3.new(0.2, 0.3, 0.2), CFrame.new(0.45, eyeY - 0.64, z - 0.02), BLACK)
end

-- Height of the root above the ground, so that the feet touch it.
function Builder.lift(id: number): number
	local def = Config.Goofs[id]
	return (BODY[def.shape].Y / 2 + 0.45) * TIER_SCALE[def.tier]
end

function Builder.build(id: number, mutation: string, cf: CFrame, weld: boolean): Model
	local def = Config.Goofs[id]
	local body = BODY[def.shape]
	local scale = TIER_SCALE[def.tier]
	local model = Instance.new("Model")
	model.Name = def.name
	local root = newRoot(model, body * scale, cf, weld)
	local ctx: Ctx = { model = model, root = root, scale = scale, weld = weld }

	add(ctx, "Body", if def.shape == "ball" then BALL else BLOCK, body, CFrame.new(), def.color)
	for _, s in { -1, 1 } do
		add(ctx, "Foot", BLOCK, Vector3.new(0.7, 0.5, 1), CFrame.new(s * 0.6, -body.Y / 2 - 0.2, -0.15), def.color:Lerp(BLACK, 0.35))
	end
	EXTRAS[def.extra](ctx, body, def.color2)
	face(ctx, body, if def.shape == "tall" then 0.75 else 0.3)

	if mutation ~= "none" then
		for _, p in model:GetChildren() do
			if p:IsA("Part") and (p.Name == "Body" or p.Name == "Body2" or p.Name == "Extra" or p.Name == "Foot") then
				if mutation == "gold" then
					p.Color = if p.Name == "Extra" then C3(255, 235, 140) else C3(255, 195, 35)
					p.Material = Enum.Material.Foil
				elseif mutation == "neon" then
					p.Material = Enum.Material.Neon
				else
					p.Material = Enum.Material.Neon
					p:SetAttribute("Rainbow", true)
				end
			end
		end
	end
	model:SetAttribute("Mutation", mutation)
	return model
end

-- Floating label: name, rarity and income.
function Builder.label(model: Model, id: number, mutation: string)
	local def = Config.Goofs[id]
	local tier = Config.Tiers[def.tier]
	local mut = (Config.Mutations :: any)[mutation]
	local gui = Instance.new("BillboardGui")
	gui.Name = "Label"
	gui.Size = UDim2.fromScale(9, 3.6)
	gui.StudsOffsetWorldSpace = Vector3.new(0, Builder.lift(id) + 2.9, 0)
	gui.MaxDistance = 90
	gui.LightInfluence = 0
	gui.Adornee = model.PrimaryPart
	local lines = {
		{ def.name, WHITE },
		{ (if mutation == "none" then "" else mut.label .. " ") .. string.upper(tier.key), if mutation == "none" then tier.color else mut.color },
		{ "$" .. Logic.format(Logic.goofIncome({ id = id, m = mutation })) .. "/s", C3(120, 255, 120) },
	}
	for i, line in lines do
		local t = Instance.new("TextLabel")
		t.BackgroundTransparency = 1
		t.Size = UDim2.fromScale(1, 0.34)
		t.Position = UDim2.fromScale(0, (i - 1) * 0.33)
		t.Font = Enum.Font.FredokaOne
		t.TextScaled = true
		t.Text = line[1] :: string
		t.TextColor3 = line[2] :: Color3
		local s = Instance.new("UIStroke")
		s.Thickness = 2
		s.Color = BLACK
		s.Parent = t
		t.Parent = gui
	end
	gui.Parent = model
end

-- Guards: big, grumpy, one look per zone ------------------------------------------------
function Builder.guard(zone: number, cf: CFrame): Model
	local z = Config.Zones[zone]
	local looks = {
		{ C3(255, 235, 215), WHITE, "tophat" },
		{ C3(60, 170, 150), C3(130, 240, 200), "tentacles" },
		{ C3(225, 170, 80), C3(50, 90, 210), "nemes" },
		{ C3(225, 240, 255), C3(90, 130, 200), "horns" },
		{ C3(75, 50, 55), C3(255, 110, 30), "spikes" },
		{ C3(120, 235, 110), C3(255, 90, 220), "antenna" },
	}
	local look = looks[zone]
	local body = Vector3.new(3, 3.2, 2.4)
	local model = Instance.new("Model")
	model.Name = "Guard" .. zone
	local root = newRoot(model, body * 2, cf, false)
	local ctx: Ctx = { model = model, root = root, scale = 2, weld = false }
	add(ctx, "Body", BLOCK, body, CFrame.new(), look[1] :: Color3)
	for _, s in { -1, 1 } do
		add(ctx, "Foot", BLOCK, Vector3.new(0.9, 0.6, 1.3), CFrame.new(s * 0.75, -body.Y / 2 - 0.25, -0.2), BLACK)
		add(ctx, "Arm", BLOCK, Vector3.new(0.7, 0.7, 1.9), CFrame.new(s * (body.X / 2 + 0.35), 0.1, -0.8), (look[1] :: Color3):Lerp(BLACK, 0.15))
		add(ctx, "Brow", BLOCK, Vector3.new(0.95, 0.25, 0.3), CFrame.new(s * 0.55, 1.0, -body.Z / 2 - 0.25) * CFrame.Angles(0, 0, s * 0.35), BLACK)
	end
	EXTRAS[look[3] :: string](ctx, body, look[2] :: Color3)
	face(ctx, body, 0.4)

	local gui = Instance.new("BillboardGui")
	gui.Name = "Label"
	gui.Size = UDim2.fromScale(12, 3)
	gui.StudsOffsetWorldSpace = Vector3.new(0, 8.5, 0)
	gui.MaxDistance = 160
	gui.LightInfluence = 0
	gui.Adornee = root
	local t = Instance.new("TextLabel")
	t.Name = "Text"
	t.BackgroundTransparency = 1
	t.Size = UDim2.fromScale(1, 1)
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.Text = "💤 " .. z.guardName
	t.TextColor3 = C3(255, 120, 110)
	local s = Instance.new("UIStroke")
	s.Thickness = 2.5
	s.Color = BLACK
	s.Parent = t
	t.Parent = gui
	gui.Parent = model
	return model
end

Builder.GuardLift = (3.2 / 2 + 0.55) * 2

return Builder
