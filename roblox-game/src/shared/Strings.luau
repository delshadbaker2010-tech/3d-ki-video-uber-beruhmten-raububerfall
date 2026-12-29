--!strict
-- Texts: { English, German }. Players with a German Roblox app see German, all others English.
-- {1}, {2} ... are filled in by the game.
local S: { [string]: { string } } = {
	-- zones
	bakery = { "CANDY BAKERY", "SÜSSE BÄCKEREI" },
	pirate = { "PIRATE BAY", "PIRATENBUCHT" },
	pyramid = { "PYRAMID", "PYRAMIDE" },
	ice = { "ICE CASTLE", "EISSCHLOSS" },
	volcano = { "VOLCANO", "VULKAN" },
	space = { "SPACE STATION", "WELTRAUM" },
	gateOk = { "✅ You are fast enough!", "✅ Du bist schnell genug!" },
	gateSlow = { "⚠️ Risky! Safe from speed {1} – you: {2}", "⚠️ Riskant! Sicher ab Tempo {1} – du: {2}" },
	grabAction = { "Grab", "Klauen" },
	stealAction = { "Steal", "Klauen" },
	sellAction = { "Sell for ${1}", "Verkaufen für ${1}" },

	-- ranks
	rookie = { "Rookie", "Anfänger" },
	bronze = { "Bronze", "Bronze" },
	silver = { "Silver", "Silber" },
	gold = { "Gold", "Gold" },
	platinum = { "Platinum", "Platin" },
	diamond = { "Diamond", "Diamant" },
	master = { "Master", "Meister" },
	grandmaster = { "Grandmaster", "Großmeister" },
	legend = { "Legend", "Legende" },
	mythic = { "Mythic", "Mythisch" },
	common = { "Common", "Gewöhnlich" },
	rare = { "Rare", "Selten" },
	epic = { "Epic", "Episch" },
	legendary = { "Legendary", "Legendär" },

	-- HUD
	perSecond = { "+${1}/s", "+${1}/s" },
	walk = { "Speed {1}", "Tempo {1}" },
	youAre = { "YOU ARE #{1}", "DU BIST #{1}" },
	toNext = { "{1} 🏆 to overtake {2}", "Noch {1} 🏆, dann überholst du {2}" },
	lead = { "👑 {1} 🏆 ahead of {2}", "👑 {1} 🏆 Vorsprung vor {2}" },
	alone = { "👑 Nobody can stop you!", "👑 Niemand hält dich auf!" },
	noGlory = { "Steal a goof to get into the ranking!", "Klau einen Goof und komm in die Rangliste!" },
	nextRank = { "{1} / {2} 🏆", "{1} / {2} 🏆" },
	goldRuns = { "🍀 {1}x golden grab", "🍀 {1}x goldener Griff" },
	run = { "RUN! 🏃", "LAUF! 🏃" },
	bringHome = { "Bring it home!", "Bring ihn nach Hause!" },
	notSaving = { "Test mode: progress is not saved", "Testmodus: Fortschritt wird nicht gespeichert" },

	-- first steps
	step1 = { "1️⃣ Run to the {1} and grab a goof!", "1️⃣ Lauf zur Zone {1} und klau einen Goof!" },
	step2 = { "2️⃣ Quick! Bring it to your base!", "2️⃣ Schnell! Bring ihn in deine Basis!" },
	step3 = { "3️⃣ Step on the green pad and collect your coins!", "3️⃣ Stell dich aufs grüne Feld und hol deine Münzen!" },
	step4 = { "4️⃣ Get faster on a treadmill in the gym!", "4️⃣ Werde auf dem Laufband im Gym schneller!" },
	step5 = { "5️⃣ Buy your first upgrade! ⬆️", "5️⃣ Kauf dein erstes Upgrade! ⬆️" },

	-- buttons and windows
	quests = { "Quests", "Quests" },
	upgrades = { "Upgrades", "Upgrades" },
	index = { "Goofs", "Goofs" },
	rebirth = { "Rebirth", "Neustart" },
	trails = { "Trails", "Spuren" },
	ranking = { "Ranking", "Rangliste" },
	codes = { "Codes", "Codes" },
	dailyTitle = { "New quests in {1}", "Neue Quests in {1}" },
	claim = { "CLAIM", "ABHOLEN" },
	done = { "DONE", "FERTIG" },
	bonusRow = { "🎁 All three: +{1} 💎 and {2} golden grabs", "🎁 Alle drei: +{1} 💎 und {2} goldene Griffe" },
	streak = { "🔥 Day {1} – tomorrow: +{2} 💎", "🔥 Tag {1} – morgen: +{2} 💎" },
	q_deposit = { "Bring {1} goofs home", "Bring {1} Goofs nach Hause" },
	q_train = { "Train for {1} seconds", "Trainiere {1} Sekunden" },
	q_collect = { "Collect coins {1} times", "Hol {1}-mal deine Münzen" },
	q_rare = { "Bring home {1} rare goofs or better", "Bring {1} seltene Goofs oder bessere heim" },
	q_upgrade = { "Buy {1} upgrades", "Kauf {1} Upgrades" },
	q_epic = { "Bring home {1} epic goofs or better", "Bring {1} epische Goofs oder bessere heim" },
	q_steal = { "Steal {1} goofs from other players", "Klau {1} Goofs von anderen Spielern" },
	q_meteor = { "Win a meteor goof", "Gewinne einen Meteor-Goof" },
	q_mutant = { "Get {1} gold, neon or rainbow goofs", "Hol {1} Gold-, Neon- oder Regenbogen-Goofs" },
	u_train = { "Trainer", "Trainer" },
	u_train_d = { "+15% speed training", "+15% Tempo beim Training" },
	u_luck = { "Luck", "Glück" },
	u_luck_d = { "+8% chance for gold, neon, rainbow", "+8% Chance auf Gold, Neon, Regenbogen" },
	u_slots = { "Space", "Platz" },
	u_slots_d = { "+1 goof in your base", "+1 Goof in deiner Basis" },
	u_shield = { "Shield", "Schild" },
	u_shield_d = { "+6 seconds shield", "+6 Sekunden Schild" },
	level = { "Level {1}", "Stufe {1}" },
	max = { "MAX", "MAX" },
	rebirthText = {
		"You get: +50% income forever, +25% training, 25 💎 and {1} 🏆\n\nYou lose: coins, speed and the upgrades Trainer, Luck and Shield.\n\nYour goofs and your space stay!",
		"Du bekommst: für immer +50% Einkommen, +25% Training, 25 💎 und {1} 🏆\n\nDu verlierst: Münzen, Tempo und die Upgrades Trainer, Glück und Schild.\n\nDeine Goofs und dein Platz bleiben!",
	},
	rebirthNow = { "Rebirths: {1}  →  income x{2}", "Neustarts: {1}  →  Einkommen x{2}" },
	rebirthGo = { "REBIRTH FOR ${1}", "NEUSTART FÜR ${1}" },
	found = { "{1} of {2} found", "{1} von {2} gefunden" },
	wear = { "WEAR", "ANZIEHEN" },
	off = { "TAKE OFF", "AUSZIEHEN" },
	t_mint = { "Mint", "Minze" },
	t_bubblegum = { "Bubblegum", "Kaugummi" },
	t_lemon = { "Lemon", "Zitrone" },
	t_ocean = { "Ocean", "Ozean" },
	t_lava = { "Lava", "Lava" },
	t_galaxy = { "Galaxy", "Galaxie" },
	t_shadow = { "Shadow", "Schatten" },
	t_royal = { "Royal", "Königlich" },
	server = { "This server", "Dieser Server" },
	world = { "World: this week", "Welt: diese Woche" },
	weekEnds = { "Ends in {1}. Top 100 get 💎, number 1 gets {2} 💎!", "Endet in {1}. Die Top 100 bekommen 💎, Nummer 1 bekommt {2} 💎!" },
	codeHint = { "Type a code", "Code eingeben" },
	redeem = { "REDEEM", "EINLÖSEN" },

	-- messages
	questDone = { "✅ Quest done! Pick up your reward.", "✅ Quest geschafft! Hol dir deine Belohnung." },
	questReward = { "+{1} 💎  +{2} 🏆", "+{1} 💎  +{2} 🏆" },
	questBonus = { "ALL QUESTS DONE!\n+{1} 💎 and {2} golden grabs", "ALLE QUESTS GESCHAFFT!\n+{1} 💎 und {2} goldene Griffe" },
	placeUp = { "⬆️ YOU ARE NOW #{1}!", "⬆️ DU BIST JETZT #{1}!" },
	overtaken = { "😱 {1} just overtook you!", "😱 {1} hat dich überholt!" },
	newKing = { "👑 {1} IS THE NEW NUMBER 1!", "👑 {1} IST DIE NEUE NUMMER 1!" },
	worldKing = { "🌍👑 {1} IS NUMBER 1 IN THE WORLD!", "🌍👑 {1} IST NUMMER 1 DER WELT!" },
	starJoined = { "⭐ {1}, number {2} in the world, is here!", "⭐ {1}, Nummer {2} der Welt, ist da!" },
	rankup = { "RANK UP!", "AUFSTIEG!" },
	otherRank = { "{1} reached {2}!", "{1} hat {2} erreicht!" },
	sold = { "Sold for ${1}", "Verkauft für ${1}" },
	fullSold = { "Base full – sold for ${1}. Buy more space!", "Basis voll – verkauft für ${1}. Kauf mehr Platz!" },
	swapped = { "{1} had to go: +${2}", "{1} musste gehen: +${2}" },
	collect = { "+${1}", "+${1}" },
	offline = { "While you were away: ${1} on your green pad!", "Während du weg warst: ${1} auf deinem grünen Feld!" },
	login = { "WELCOME BACK! DAY {1}\n+{2} 💎", "WILLKOMMEN ZURÜCK! TAG {1}\n+{2} 💎" },
	weekReward = { "LAST WEEK YOU WERE #{1} IN THE WORLD!\n+{2} 💎", "LETZTE WOCHE WARST DU #{1} DER WELT!\n+{2} 💎" },
	handsFull = { "Your hands are full!", "Du trägst schon einen Goof!" },
	needRank = { "Reach Rookie III to rob players", "Erreiche Anfänger III, um Spieler auszurauben" },
	protected = { "This player is new and protected", "Dieser Spieler ist neu und geschützt" },
	shielded = { "🛡️ The shield is on!", "🛡️ Der Schild ist an!" },
	robbedEnough = { "This base was robbed enough. Try another one!", "Diese Basis wurde genug beklaut. Nimm eine andere!" },
	alarm = { "🚨 {1} IS STEALING {2}! Slap them!", "🚨 {1} KLAUT {2}! Hau drauf!" },
	robbed = { "{1} got away. Insurance pays ${2} – take revenge for double 🏆!", "{1} ist entkommen. Versicherung zahlt ${2} – räche dich für doppelte 🏆!" },
	revenge = { "😈 REVENGE! Double glory!", "😈 RACHE! Doppelter Ruhm!" },
	defended = { "🛡️ Saved your goof!", "🛡️ Dein Goof ist gerettet!" },
	slappedDown = { "{1} slapped the goof out of your hands!", "{1} hat dir den Goof aus der Hand gehauen!" },
	ownerLeft = { "The owner left, the goof went with them", "Der Besitzer ist weg, der Goof auch" },
	shieldOn = { "🛡️ Shield on for {1} seconds", "🛡️ Schild an für {1} Sekunden" },
	caught = { "{1} got you! Train to speed {2}.", "{1} hat dich erwischt! Trainiere auf Tempo {2}." },
	newGoof = { "📖 New: {1}! +{2} 💎", "📖 Neu: {1}! +{2} 💎" },
	bigFind = { "🤩 {1} got {2}!", "🤩 {1} hat {2} geholt!" },
	meteorTaken = { "☄️ {1} has the meteor goof! Slap it out!", "☄️ {1} hat den Meteor-Goof! Hau ihn raus!" },
	meteorWon = { "☄️ {1} brought {2} home!", "☄️ {1} hat {2} nach Hause gebracht!" },
	tooPoor = { "Not enough coins", "Nicht genug Münzen" },
	noGems = { "Not enough 💎", "Nicht genug 💎" },
	bought = { "Got it!", "Gekauft!" },
	reborn = { "REBIRTH {1}!", "NEUSTART {1}!" },
	codeWrong = { "This code does not exist", "Diesen Code gibt es nicht" },
	codeUsed = { "You already used this code", "Diesen Code hast du schon benutzt" },
	codeOk = { "+{1} 💎 and {2} golden grab", "+{1} 💎 und {2} goldener Griff" },
	event_goldrush = { "✨ GOLD RUSH! Every goof is golden!", "✨ GOLDRAUSCH! Jeder Goof wird golden!" },
	event_doubleglory = { "🏆 DOUBLE GLORY! Climb now!", "🏆 DOPPELTER RUHM! Jetzt aufsteigen!" },
	event_sleepy = { "💤 SLEEPY GUARDS! They are slow!", "💤 MÜDE WÄCHTER! Sie sind langsam!" },
	event_meteor = { "☄️ METEOR! Get the goof in the plaza!", "☄️ METEOR! Hol den Goof auf dem Platz!" },
	eventShort_goldrush = { "✨ Gold rush", "✨ Goldrausch" },
	eventShort_doubleglory = { "🏆 Double glory", "🏆 Doppelter Ruhm" },
	eventShort_sleepy = { "💤 Sleepy guards", "💤 Müde Wächter" },
	eventShort_meteor = { "☄️ Meteor", "☄️ Meteor" },
}

local Strings = { all = S, column = 1 }

function Strings.setLocale(locale: string)
	Strings.column = if string.sub(string.lower(locale), 1, 2) == "de" then 2 else 1
end

function Strings.get(key: string, ...: any): string
	local entry = S[key]
	if not entry then
		return key
	end
	local args = { ... }
	return (string.gsub(entry[Strings.column], "{(%d)}", function(n)
		local value = args[tonumber(n) :: number]
		return if value == nil then "" else tostring(value)
	end))
end

return Strings
