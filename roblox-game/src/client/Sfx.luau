--!strict
-- Sounds. Short effects ship with every Roblox client, melodies are played by changing the pitch.
local SoundService = game:GetService("SoundService")
local ContentProvider = game:GetService("ContentProvider")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("Shared").Config)

local Sfx = {}

local IDS: { [string]: string } = {
	ping = "rbxasset://sounds/electronicpingshort.mp3",
	tada = "rbxasset://sounds/victory.mp3",
	snap = "rbxasset://sounds/snap.mp3",
	click = "rbxasset://sounds/clickfast.mp3",
	switch = "rbxasset://sounds/switch.mp3",
	swing = "rbxasset://sounds/swordslash.mp3",
	hit = "rbxasset://sounds/hit.mp3",
	splat = "rbxasset://sounds/splat.mp3",
	bass = "rbxasset://sounds/bass.mp3",
	flash = "rbxasset://sounds/flashbulb.mp3",
	plunk = "rbxasset://sounds/Kerplunk.mp3",
	jingle = "rbxassetid://3422389728",
}
local pool: { [string]: { Sound } } = {}
local cursor: { [string]: number } = {}
local group = Instance.new("SoundGroup")
group.Name = "Effects"
group.Parent = SoundService

for name, id in IDS do
	local list = {}
	for i = 1, 4 do
		local s = Instance.new("Sound")
		s.Name = name
		s.SoundId = id
		s.SoundGroup = group
		s.Parent = group
		list[i] = s
	end
	pool[name] = list
	cursor[name] = 0
end
task.spawn(function()
	pcall(function()
		ContentProvider:PreloadAsync(group:GetChildren())
	end)
end)

function Sfx.play(name: string, pitch: number?, volume: number?)
	local list = pool[name]
	cursor[name] = cursor[name] % #list + 1
	local s = list[cursor[name]]
	s.PlaybackSpeed = pitch or 1
	s.Volume = volume or 0.5
	s.TimePosition = 0
	s:Play()
end

-- notes in semitones above the original pitch
function Sfx.melody(notes: { number }, gap: number, volume: number?)
	task.spawn(function()
		for _, n in notes do
			Sfx.play("ping", 2 ^ (n / 12), volume or 0.35)
			task.wait(gap)
		end
	end)
end

-- Coins sound higher the faster they follow each other.
local combo, lastCoin = 0, 0
function Sfx.coin()
	local now = os.clock()
	combo = if now - lastCoin < 2.5 then math.min(combo + 1, 12) else 0
	lastCoin = now
	Sfx.melody({ combo, combo + 7 }, 0.06, 0.3)
end

-- Music ------------------------------------------------------------------------------------
local music = Instance.new("Sound")
music.Name = "Music"
music.Volume = 0.16
music.Parent = SoundService
local track = 0
Sfx.musicOn = true
local function nextTrack()
	track = track % #Config.Music + 1
	music.SoundId = Config.Music[track]
	music:Play()
end
music.Ended:Connect(nextTrack)
function Sfx.startMusic()
	nextTrack()
end
function Sfx.toggleMusic(): boolean
	Sfx.musicOn = not Sfx.musicOn
	music.Volume = if Sfx.musicOn then 0.16 else 0
	return Sfx.musicOn
end
function Sfx.musicSpeed(speed: number)
	music.PlaybackSpeed = speed
end

return Sfx
