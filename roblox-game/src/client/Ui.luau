--!strict
-- Building blocks of the interface: thick outlines, round corners, strong colours, bouncy buttons.
local TweenService = game:GetService("TweenService")
local Sfx = require(script.Parent.Sfx)

local Ui = {}
local C3 = Color3.fromRGB
Ui.INK = C3(35, 28, 60)
Ui.WHITE = C3(255, 255, 255)
Ui.CREAM = C3(255, 248, 235)
Ui.GREEN = C3(85, 215, 95)
Ui.RED = C3(255, 85, 95)
Ui.YELLOW = C3(255, 210, 60)
Ui.BLUE = C3(75, 165, 255)
Ui.PINK = C3(255, 110, 190)
Ui.PURPLE = C3(160, 105, 255)
Ui.GREY = C3(165, 165, 185)

type Props = { [string]: any }

function Ui.make(class: string, parent: Instance?, props: Props): any
	local o = Instance.new(class) :: any
	if o:IsA("GuiObject") then
		o.BorderSizePixel = 0
	end
	for k, v in props do
		o[k] = v
	end
	o.Parent = parent
	return o
end

function Ui.corner(o: Instance, radius: number)
	Ui.make("UICorner", o, { CornerRadius = UDim.new(0, radius) })
end

function Ui.border(o: Instance, thickness: number, color: Color3?)
	Ui.make("UIStroke", o, { Thickness = thickness, Color = color or Ui.INK, ApplyStrokeMode = Enum.ApplyStrokeMode.Border })
end

function Ui.shine(o: Instance)
	Ui.make("UIGradient", o, { Rotation = 90, Color = ColorSequence.new(C3(255, 255, 255), C3(205, 205, 225)) })
end

function Ui.box(parent: Instance?, color: Color3, props: Props): Frame
	local f = Ui.make("Frame", parent, { BackgroundColor3 = color })
	for k, v in props do
		f[k] = v
	end
	Ui.corner(f, 14)
	Ui.border(f, 3)
	return f
end

-- size is the text height in pixels
function Ui.label(parent: Instance?, text: string, size: number, props: Props): TextLabel
	local t = Ui.make("TextLabel", parent, {
		BackgroundTransparency = 1,
		Font = Enum.Font.FredokaOne,
		Text = text,
		TextSize = size,
		TextColor3 = Ui.WHITE,
		TextWrapped = true,
	})
	for k, v in props do
		t[k] = v
	end
	Ui.make("UIStroke", t, { Thickness = math.clamp(size / 11, 1.5, 4), Color = Ui.INK })
	return t
end

function Ui.pop(o: GuiObject, from: number?)
	local scale = o:FindFirstChildOfClass("UIScale") or Ui.make("UIScale", o, {})
	local s = scale :: UIScale
	s.Scale = from or 0.6
	TweenService:Create(s, TweenInfo.new(0.35, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1 }):Play()
end

function Ui.button(parent: Instance?, text: string, color: Color3, size: number, props: Props, click: () -> ()): TextButton
	local b = Ui.make("TextButton", parent, { BackgroundColor3 = color, Text = "", AutoButtonColor = true })
	for k, v in props do
		b[k] = v
	end
	Ui.corner(b, 12)
	Ui.border(b, 3)
	Ui.shine(b)
	Ui.label(b, text, size, { Name = "Text", Size = UDim2.fromScale(1, 1) })
	b.Activated:Connect(function()
		Sfx.play("click", 1.2, 0.5)
		Ui.pop(b, 0.85)
		click()
	end)
	return b
end

function Ui.setButton(b: TextButton, text: string, color: Color3)
	(b:FindFirstChild("Text") :: TextLabel).Text = text
	b.BackgroundColor3 = color
end

function Ui.list(parent: Instance, gap: number, horizontal: boolean?, align: Enum.HorizontalAlignment?): UIListLayout
	return Ui.make("UIListLayout", parent, {
		Padding = UDim.new(0, gap),
		FillDirection = if horizontal then Enum.FillDirection.Horizontal else Enum.FillDirection.Vertical,
		HorizontalAlignment = align or Enum.HorizontalAlignment.Center,
		VerticalAlignment = if horizontal then Enum.VerticalAlignment.Center else Enum.VerticalAlignment.Top,
		SortOrder = Enum.SortOrder.LayoutOrder,
	})
end

function Ui.bar(parent: Instance?, color: Color3, props: Props): (Frame, Frame)
	local back = Ui.box(parent, C3(70, 60, 105), props)
	local fill = Ui.make("Frame", back, { Size = UDim2.fromScale(0, 1), BackgroundColor3 = color })
	Ui.corner(fill, 14)
	Ui.shine(fill)
	return back, fill
end

function Ui.fill(fill: Frame, share: number)
	TweenService:Create(fill, TweenInfo.new(0.35, Enum.EasingStyle.Quad), { Size = UDim2.fromScale(math.clamp(share, 0, 1), 1) }):Play()
end

return Ui
