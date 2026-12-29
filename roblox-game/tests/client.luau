-- Runs the real client against the real server and writes pictures' raw data.
-- lune run tests/client <output folder> [locale] [width] [height]
local process = require("@lune/process")
local fs = require("@lune/fs")
local serde = require("@lune/serde")
local roblox = require("@lune/roblox")
local Mock = require("./roblox_mock")
local out, locale = process.args[1], process.args[2] or "de-de"
Mock.locale = locale
Mock.screen = roblox.Vector2.new(tonumber(process.args[3]) or 1280, tonumber(process.args[4]) or 720)

local function ok(where: string)
	if #Mock.errors > 0 then
		error("SCRIPT ERROR at " .. where .. ":\n" .. table.concat(Mock.errors, "\n---\n"))
	end
end
local remotes
Mock.sent = function(player, name, ...)
	if player.Name == "Ana" then
		Mock.signalOf(remotes:FindFirstChild(name), "OnClientEvent"):Fire(...)
	end
end
local server = Mock.environment("server")
local World = server("src/server/World.luau")
server("src/server/Main.server.luau")
remotes = Mock.replicated:FindFirstChild("Remotes")
local ana, ben = Mock.newPlayer("Ana", 1), Mock.newPlayer("Ben", 2)
Mock.players = { ana, ben }
Mock.PlayerAdded:Fire(ana)
Mock.PlayerAdded:Fire(ben)
local client = Mock.environment("client", ana)
client("src/client/Main.client.luau")
ok("start")

local function c3(c)
	return { math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5) }
end
local function u2(u)
	return { u.X.Scale, u.X.Offset, u.Y.Scale, u.Y.Offset }
end
local function dumpGui(name: string)
	local function node(o): any
		local n: any = { class = o.ClassName, children = {} }
		if o:IsA("GuiObject") then
			n.pos, n.size, n.anchor = u2(o.Position), u2(o.Size), { o.AnchorPoint.X, o.AnchorPoint.Y }
			n.visible, n.z, n.order, n.rot = o.Visible, o.ZIndex, o.LayoutOrder, o.Rotation
			n.bg, n.alpha = c3(o.BackgroundColor3), 1 - o.BackgroundTransparency
			n.auto = o.AutomaticSize.Name
			if o:IsA("TextLabel") or o:IsA("TextButton") or o:IsA("TextBox") then
				n.text, n.textSize, n.color, n.align = o.Text, o.TextSize, c3(o.TextColor3), o.TextXAlignment.Name
				if o:IsA("TextBox") and o.Text == "" then
					n.text = o.PlaceholderText
				end
			end
		elseif o:IsA("UIStroke") then
			n.thickness, n.color, n.alpha = o.Thickness, c3(o.Color), 1 - o.Transparency
		elseif o:IsA("UICorner") then
			n.radius = o.CornerRadius.Offset
		elseif o:IsA("UIScale") then
			n.scale = o.Scale
		elseif o:IsA("UIListLayout") then
			n.gap, n.dir = o.Padding.Offset, o.FillDirection.Name
		elseif o:IsA("UIGridLayout") then
			n.cell, n.pad = u2(o.CellSize), u2(o.CellPadding)
		elseif o:IsA("UIGradient") then
			n.rot = o.Rotation
			local k = o.Color.Keypoints
			n.from, n.to = c3(k[1].Value), c3(k[#k].Value)
		end
		for _, child in o:GetChildren() do
			table.insert(n.children, node(child))
		end
		return n
	end
	fs.writeFile(out .. "/gui_" .. name .. ".json", serde.encode("json", node(ana.PlayerGui:FindFirstChild("Goof"))))
end
local function dumpWorld(name: string)
	local parts, labels = {}, {}
	for _, d in Mock.workspace:GetDescendants() do
		if d:IsA("Part") and d.Transparency < 1 then
			table.insert(parts, { cf = { d.CFrame:GetComponents() }, s = { d.Size.X, d.Size.Y, d.Size.Z }, c = c3(d.Color), t = d.Transparency, k = d.Shape.Name, m = d.Material.Name })
		elseif d:IsA("TextLabel") then
			local g = d.Parent
			local at = if g:IsA("BillboardGui") then g.Adornee else g.Parent
			if at and d.Text ~= "" and at:IsDescendantOf(Mock.workspace) then
				local l: any = { text = d.Text, c = c3(d.TextColor3), p = u2(d.Position), s = u2(d.Size), cf = { at.CFrame:GetComponents() }, size = { at.Size.X, at.Size.Y, at.Size.Z }, align = d.TextXAlignment.Name }
				if g:IsA("BillboardGui") then
					local o = if g.StudsOffsetWorldSpace.Magnitude > 0 then g.StudsOffsetWorldSpace else g.StudsOffset
					l.board = { g.Size.X.Scale, g.Size.Y.Scale, o.Y }
					l.far = g.MaxDistance
				else
					l.face = g.Face.Name
				end
				table.insert(labels, l)
			end
		end
	end
	fs.writeFile(out .. "/world_" .. name .. ".json", serde.encode("json", { parts = parts, labels = labels }))
end

Mock.run(12, 0.1)
ok("greetings")
dumpGui("start")
local V3, CF = roblox.Vector3, roblox.CFrame
local function put(p, at)
	p.Character:PivotTo(CF.new(at + V3.new(0, 3, 0)))
end
local function grab(p, zone)
	for _, m in Mock.workspace:GetChildren() do
		if m:HasTag("Goof") and World.inZone(World.zones[zone], Mock.position(m.PrimaryPart)) then
			put(p, Mock.position(m.PrimaryPart))
			Mock.signalOf(m.PrimaryPart:FindFirstChildOfClass("ProximityPrompt"), "Triggered"):Fire(p)
			return
		end
	end
end
-- both players fill their bases
for i = 1, 8 do
	for _, p in { ana, ben } do
		grab(p, if p == ana then (i % 6) + 1 else (i * 2 % 6) + 1)
		Mock.run(0.1)
		put(p, V3.new(0, 0, 60))
	end
	Mock.run(20, 0.1)
	for _, p in { ana, ben } do
		for _, b in World.bases do
			if b.spawn == p.RespawnLocation then
				put(p, b.cf.Position)
			end
		end
	end
	Mock.run(2, 0.1)
end
ok("goofs")
for _, b in World.bases do
	if b.spawn == ana.RespawnLocation then
		put(ana, b.collect)
	end
end
Mock.run(30, 0.1)
ok("money")

-- every window
local gui = ana.PlayerGui:FindFirstChild("Goof")
local function press(b)
	Mock.signalOf(b, "Activated"):Fire()
	Mock.run(0.5, 0.05)
end
local buttons = {}
for _, d in gui:GetDescendants() do
	if d:IsA("UIGridLayout") then
		for _, b in d.Parent:GetChildren() do
			if b:IsA("TextButton") then
				buttons[b.LayoutOrder] = b
			end
		end
	end
end
Mock.run(6, 0.1)
for i, name in { "quests", "upgrades", "index", "rebirth", "trails", "ranking", "codes" } do
	press(buttons[i])
	dumpGui(name)
	ok("window " .. name)
	-- press everything inside
	if name ~= "rebirth" then
		for _, d in gui:GetDescendants() do
			if d:IsA("TextButton") and d.Parent and d.Parent.Parent and d.Parent.Parent:IsA("ScrollingFrame") then
				press(d)
			end
		end
	end
	ok("buttons in " .. name)
	press(buttons[i])
end
press(buttons[8])

-- every kind of message
local notify = Mock.signalOf(remotes:FindFirstChild("Notify"), "OnClientEvent")
Mock.run(20, 0.1)
for _, n in {
	{ "good", "revenge" }, { "info", "otherRank", "Ben", "gold" }, { "info", "bigFind", "Ben", "Cosmo King" }, { "bad", "caught", "Chef", 20 }, { "warn", "overtaken", "Ben" },
	{ "quest", "questDone", "deposit" }, { "buy", "bought" }, { "coins", "collect", 1500 }, { "grab", "grab", 1, 4, "rainbow" }, { "grab", "grab", 1, 1, "none" },
	{ "deposit", "deposit", 24, "gold", 90 }, { "train", "train", 1 }, { "caught", "caught", "Chef", 20 }, { "alarm", "alarm", "Ben", "Toasty Tim" },
	{ "slapped", "slapped", V3.new(1, 1, 1) }, { "hit", "hit" }, { "place", "placeUp", 1 }, { "king", "newKing", "Ana" }, { "king", "starJoined", "Ana", 1 },
	{ "rankup", "rankup", 7, 40, 1 }, { "banner", "login", 3, 15 }, { "event", "event_meteor" },
} do
	notify:Fire(table.unpack(n))
	Mock.run(3, 0.05)
	ok("message " .. n[1])
end
Mock.run(15, 0.1)
notify:Fire("rankup", "rankup", 10, 60, 1)
notify:Fire("coins", "collect", 1500)
notify:Fire("deposit", "deposit", 11, "gold", 90)
Mock.run(0.6, 0.05)
dumpGui("rankup")
Mock.run(10, 0.1)
grab(ana, 6)
Mock.run(0.6, 0.05)
dumpGui("chase")
dumpWorld("world")
ok("end")
local missing = 0
for id in Mock.sounds do
	missing += 1
end
print("client ran without errors, " .. missing .. " different sounds were used")
