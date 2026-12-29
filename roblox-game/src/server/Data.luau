--!strict
-- Saves players. One server at a time owns a profile, so goofs cannot be duplicated by server hopping.
local DataStoreService = game:GetService("DataStoreService")
local HttpService = game:GetService("HttpService")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Logic = require(Shared.Logic)

local Data = {}
local LOCK_SECONDS = 300
local serverId = HttpService:GenerateGUID(false)

local store: any = nil
do
	local ok, result = pcall(function()
		return DataStoreService:GetDataStore("Players_" .. Config.DataVersion)
	end)
	if ok then
		store = result
	else
		warn("[Data] No data store:", result)
	end
end

-- In Studio without API access the game still runs, it just does not save.
Data.offline = store == nil

-- Returns the data, or nil when it could not be loaded (then the player must not play,
-- otherwise an empty profile would overwrite the real one).
function Data.load(userId: number, stillHere: () -> boolean): any?
	if not store then
		return if RunService:IsStudio() then Logic.newData() else nil
	end
	for attempt = 1, 8 do
		if not stillHere() then
			return nil
		end
		local locked = false
		local ok, result = pcall(function()
			return store:UpdateAsync("u" .. userId, function(old: any): any
				locked = false
				local profile = old or { data = Logic.newData() }
				local lock = profile.lock
				if lock and lock.server ~= serverId and os.time() - lock.time < LOCK_SECONDS and attempt < 8 then
					locked = true
					return nil
				end
				profile.lock = { server = serverId, time = os.time() }
				return profile
			end)
		end)
		if ok and result and not locked then
			return Logic.reconcile(result.data, Logic.newData())
		end
		if not ok then
			warn("[Data] load failed:", result)
			if RunService:IsStudio() then
				Data.offline = true
				store = nil
				return Logic.newData()
			end
		end
		task.wait(4)
	end
	return nil
end

function Data.save(userId: number, data: any, release: boolean): boolean
	if not store then
		return false
	end
	for _ = 1, 3 do
		local ok, err = pcall(function()
			store:UpdateAsync("u" .. userId, function(old: any): any
				if old and old.lock and old.lock.server ~= serverId then
					return nil -- another server owns this profile now
				end
				return {
					data = data,
					lock = if release then nil else { server = serverId, time = os.time() },
				}
			end)
		end)
		if ok then
			return true
		end
		warn("[Data] save failed:", err)
		task.wait(1)
	end
	return false
end

return Data
