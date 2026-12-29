--!strict
-- Everything that moves or sparkles, only on this player's screen.
local CollectionService = game:GetService("CollectionService")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Builder = require(Shared.GoofBuilder)
local Ui = require(script.Parent.Ui)

local Effects = {}
local me = Players.LocalPlayer
local gui: ScreenGui
local shake = 0

function Effects.setGui(g: ScreenGui)
	gui = g
end

-- Paper confetti over the whole screen
function Effects.confetti(count: number)
	for _ = 1, count do
		local x = math.random()
		local size = math.random(8, 18)
		local f = Ui.make("Frame", gui, {
			Size = UDim2.fromOffset(size, size * 0.6),
			Position = UDim2.new(x, 0, -0.05, 0),
			Rotation = math.random(0, 360),
			BackgroundColor3 = Config.BaseColors[math.random(1, 8)],
			ZIndex = 50,
		})
		local t = 1.4 + math.random() * 1.4
		TweenService:Create(f, TweenInfo.new(t, Enum.EasingStyle.Sine, Enum.EasingDirection.In), {
			Position = UDim2.new(x + (math.random() - 0.5) * 0.25, 0, 1.08, 0),
			Rotation = math.random(-700, 700),
		}):Play()
		task.delay(t, f.Destroy, f)
	end
end

-- Coins fly from the middle of the screen to the coin counter.
function Effects.coins(target: GuiObject, count: number, icon: string)
	for i = 1, count do
		task.delay(i * 0.04, function()
			local l = Ui.label(gui, icon, 30, {
				Size = UDim2.fromOffset(40, 40),
				AnchorPoint = Vector2.new(0.5, 0.5),
				Position = UDim2.new(0.5, math.random(-90, 90), 0.6, math.random(-60, 60)),
				ZIndex = 40,
			})
			local goal = target.AbsolutePosition - gui.AbsolutePosition + Vector2.new(20, target.AbsoluteSize.Y / 2)
			local tween = TweenService:Create(l, TweenInfo.new(0.55, Enum.EasingStyle.Back, Enum.EasingDirection.In), { Position = UDim2.fromOffset(goal.X, goal.Y) })
			tween.Completed:Once(function()
				l:Destroy()
				Ui.pop(target, 1.12)
			end)
			tween:Play()
		end)
	end
end

-- Sparks around a player
function Effects.burst(at: Vector3, color: Color3, count: number)
	local a = Instance.new("Attachment")
	a.WorldPosition = at
	a.Parent = workspace.Terrain
	local e = Instance.new("ParticleEmitter")
	e.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	e.Color = ColorSequence.new(color, Ui.WHITE)
	e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.6), NumberSequenceKeypoint.new(1, 0) })
	e.Lifetime = NumberRange.new(0.7, 1.3)
	e.Speed = NumberRange.new(14, 30)
	e.SpreadAngle = Vector2.new(180, 180)
	e.Acceleration = Vector3.new(0, -30, 0)
	e.LightEmission = 0.7
	e.Enabled = false
	e.Parent = a
	e:Emit(count)
	task.delay(2, a.Destroy, a)
end

function Effects.shake(amount: number)
	shake = math.max(shake, amount)
end

-- Movement of goofs, guards, belts and rainbow colours ----------------------------------------------
local home: { [Model]: CFrame } = {}
local guardAt: { [Model]: { position: Vector3, look: Vector3 } } = {}
CollectionService:GetInstanceRemovedSignal("Goof"):Connect(function(m)
	home[m :: Model] = nil
end)

local rainbow: { [Part]: boolean } = {}
local function watch(d: Instance)
	if d:IsA("Part") and d:GetAttribute("Rainbow") then
		rainbow[d] = true
	end
end
workspace.DescendantAdded:Connect(watch)
workspace.DescendantRemoving:Connect(function(d)
	rainbow[d :: Part] = nil
end)
for _, d in workspace:GetDescendants() do
	watch(d)
end

function Effects.nearestAwakeGuard(position: Vector3): number
	local best = math.huge
	for _, m in CollectionService:GetTagged("Guard") do
		if m:GetAttribute("Awake") then
			local p = m:GetAttribute("Pos") :: Vector3?
			if p then
				best = math.min(best, (p - position).Magnitude)
			end
		end
	end
	return best
end

RunService.RenderStepped:Connect(function(dt)
	local camera = workspace.CurrentCamera
	if not camera then
		return
	end
	local t = os.clock()
	local eye = camera.CFrame.Position
	for _, m in CollectionService:GetTagged("Goof") do
		if m:IsA("Model") and m.PrimaryPart and m:IsDescendantOf(workspace) then
			local spot = m:GetAttribute("Home") or home[m]
			if not spot then
				spot = m:GetPivot()
				home[m] = spot
			end
			local cf = spot :: CFrame
			if (cf.Position - eye).Magnitude < 110 then
				local phase = t * 5 + cf.Position.X + cf.Position.Z
				m:PivotTo(cf * CFrame.new(0, math.abs(math.sin(phase)) * 0.55, 0) * CFrame.Angles(0, math.sin(phase * 0.5) * 0.35, math.cos(phase) * 0.07))
			end
		end
	end
	for _, m in CollectionService:GetTagged("Guard") do
		if m:IsA("Model") and m.PrimaryPart then
			local goal = m:GetAttribute("Pos") :: Vector3
			local awake = m:GetAttribute("Awake") == true
			local state = guardAt[m]
			if not state then
				state = { position = goal, look = m:GetPivot().LookVector }
				guardAt[m] = state
			end
			local move = goal - state.position
			state.position = state.position:Lerp(goal, 1 - math.exp(-12 * dt))
			if move.Magnitude > 0.4 then
				local look = state.look:Lerp(Vector3.new(move.X, 0, move.Z).Unit, 1 - math.exp(-10 * dt))
				if look.Magnitude > 0.05 then
					state.look = look
				end
			end
			local hop = if awake then math.abs(math.sin(t * 11)) * 1.3 else math.sin(t * 2) * 0.12
			local at = state.position + Vector3.new(0, Builder.GuardLift + hop, 0)
			m:PivotTo(CFrame.lookAt(at, at + state.look) * CFrame.Angles(if awake then -0.12 else 0.1, 0, if awake then math.sin(t * 11) * 0.12 else 0))
			local label = m:FindFirstChild("Label")
			local text = label and label:FindFirstChild("Text")
			if text and text:IsA("TextLabel") then
				text.Text = (if awake then "😡 " else "💤 ") .. Config.Zones[m:GetAttribute("Zone") :: number].guardName
			end
		end
	end
	local color = Color3.fromHSV(t * 0.35 % 1, 0.75, 1)
	for p in rainbow do
		p.Color = color
	end
	if shake > 0.02 then
		camera.CFrame *= CFrame.Angles((math.random() - 0.5) * shake * 0.05, (math.random() - 0.5) * shake * 0.05, 0)
		shake *= math.exp(-7 * dt)
	end
end)

-- The arrow of the first steps: a line of light from the player to the goal
local beam: Beam? = nil
local from: Attachment? = nil
local to: Attachment? = nil
function Effects.guide(target: Vector3?)
	local character = me.Character
	local r = character and character:FindFirstChild("HumanoidRootPart")
	if not target or not r then
		if beam then
			beam.Enabled = false
		end
		return
	end
	if not beam or not from or from.Parent ~= r then
		if beam then
			beam:Destroy()
		end
		if to then
			to:Destroy()
		end
		local a, b, line = Instance.new("Attachment"), Instance.new("Attachment"), Instance.new("Beam")
		a.Position = Vector3.new(0, -2, 0)
		a.Parent = r
		b.Parent = workspace.Terrain
		line.Attachment0, line.Attachment1 = a, b
		line.Width0, line.Width1 = 1.2, 2.4
		line.FaceCamera = true
		line.LightEmission = 0.6
		line.LightInfluence = 0
		line.Color = ColorSequence.new(Ui.YELLOW, Ui.PINK)
		line.Transparency = NumberSequence.new(0.25)
		line.Parent = b
		from, to, beam = a, b, line
	end
	(to :: Attachment).WorldPosition = target;
	(beam :: Beam).Enabled = true
end

return Effects
