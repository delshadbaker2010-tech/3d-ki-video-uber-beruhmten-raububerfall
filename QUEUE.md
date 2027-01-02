# Episode queue

Retention lesson (USA vs. China): the steep loss was 0:04 to 0:09, during the spoken "Just a scenario. But the numbers? Real." From USA vs. Japan on: "just a scenario" only as a label on screen, round one by about 0:08, short ending.

Second curve (USA vs. the world part 2, 699 views): the same loss at 0:04 to 0:07 during "This is just a scenario. But the numbers are real.", and a cliff from 54% to 39% at 0:56, exactly at "Who wins? Take a guess. Nobody." So: never resolve with "nobody wins" before the end, keep the score open (1:1) and play the deciding round last, then a very short serious line and the question.
Length rule: every video is at least 1:00 and at most 1:35. New episodes aim for 65 to 80 seconds; if a topic needs more, pick another topic.
Rules: English voice, 3D cartoon style, 9:16, facts checked with at least two sources, nothing invented as fact.
Checklist from the Alcatraz review: action in the first second, faces never hidden, a guess question for viewers,
near-silence before reveals, no cropped text, open ending with an A/B question, last line spoken on screen.

Style since episode 4 (channel owner's wish): funny instead of serious. Lively voice am_puck; slang in small doses (bro, bruh,
my guy, lowkey, main character, side quest, left on read, aura points); one gag per beat with its own sound (gags.py), punch-ins,
black-and-white freeze, rewind (fx.json), pop-up texts (extra.json with colour G/R). Tension parts stay tense. Jokes never at victims' cost.
Search current memes before writing. No borrowed clips or songs: all sounds are synthesised, so no copyright strikes.
Workflow: script.json -> voice.py am_puck -> align.py -> scenes.py -> prev.sh -> build.sh -> audio.py -> finish.sh -> check -> send -> push.

Topic mix (owner's wish, 27 Dec): not only heists. Also accidents with atomic bombs, "what if" scenarios, how wars began and ended,
dictators, war crimes. Tone rule: comedy only where nobody was harmed; war crimes and real victims get a serious tone, no gags, no gore.
"What if" videos: say clearly that it is a scenario, use published models and name the assumptions; no instructions for building anything.

1. [x] D. B. Cooper, 1971 (episodes/db_cooper), funny
2. [x] The US accidentally dropped two atomic bombs on itself: Goldsboro, 1961 (episodes/goldsboro), tense + dark humour
3. [x] What if an atomic bomb hit Berlin today? Rings, minutes, fallout, what helps (episodes/berlin), serious
4. [x] The man who prevented a nuclear war: Stanislav Petrov, 1983 (episodes/petrov), tense + light humour
5. [x] How World War I started: a wrong turn in Sarajevo, 1914 (episodes/sarajevo), and how it ended
6. [x] What if Hitler had been caught alive? Trial at Nuremberg, he is never shown (episodes/dock), serious
7. [x] What if Nazi Germany had won the war? What the real plans say, why it was unlikely (episodes/whatif_won), serious
8. [x] What if a dictator like Stalin were still alive today? (episodes/whatif_today), serious
9. [x] The Emu War, 1932: an army loses to birds (episodes/emu_war), funny (replaces Gardner)
10. [x] Fortaleza tunnel, 2005, funny -> episodes/tunnel
11. [ ] Hatton Garden, 2015, funny
12. [x] A misread note opens the Berlin Wall, 1989 (episodes/wall), funny
13. [x] The submarine officer who said no, Cuban Missile Crisis 1962 (episodes/sub), tense
14. [x] "Who would win?" series, part 1: America vs. the entire world, no nukes (episodes/us_world), funny
14b. [x] New version of 14 with the world map as main stage (episodes/us_world2): cause, who joins, strategy, final boss, deaths, one-country world. Trump as a cartoon caricature (asked for by the owner; no invented quotes)
15. [x] "Who would win?" part 2: Russia attacks the USA (episodes/rus_usa); Russia is a cartoon bear, no real leader because of the ongoing war
Series rule: always say it is a scenario, world map as overview (who is against whom, step by step), cause, strategy, losses, winner; leaders only as friendly cartoon caricatures without invented quotes, no ongoing-war jokes, nukes part serious.
Later ideas (check facts first): Nuremberg trials,
Chernobyl 1986
Dictator rule: never cool, never a hero, no aura points, no party symbols; name the victims' side and the crimes plainly.
Removed by the owner: Gardner Museum

Done: Antwerp, Mona Lisa, Alcatraz

## Learnings from the channel stats (28 Dec 2026, small numbers, so only a trend)
- YouTube views: Antwerp 44 (1 day), Mona Lisa 74 (22 h), D. B. Cooper 1133 (6 h), Goldsboro 650 (3 h). The two slang videos are far ahead.
- TikTok average watch time: 10.0 / 11.9 / 14.3 / 19.4 s (same order); only 4-6 % watch to the end.
- Rules for new videos: youth slang from start to end (except serious parts), one cool main character, wildest moment in the first 3 s, something new about every 10 s, length 1:00-1:05.
- Subtitles must stay clear of the right-hand buttons of TikTok/Shorts (long words were covered): narrower lines.

## Slang + crime list (owner's wish, 28 Dec 2026: lots of youth slang, stay close to crimes)
16. [x] The one million dollar Lego heist, Mojave 2026 (episodes/lego); suspects never named, "innocent until proven guilty"; own bricks and heads, no logo
17. [ ] The KitKat heist 2026: 413,793 bars (12 t) gone between Italy and Poland, not found in the latest reports seen (July 2026); company launched a tracker. Fake-police detail unconfirmed: leave out
18. [ ] The man who sold the Eiffel Tower, twice: Victor Lustig 1925 (Smithsonian, Mental Floss); details partly legend, say so
19. [ ] The lemon juice bank robber: McArthur Wheeler 1995, thought juice made him invisible to cameras; armed robbery, so no jokes about the staff
20. [ ] The golden toilet, Blenheim Palace 2019: gone in about five and a half minutes, never recovered; two men jailed 2025
21. [ ] The maple syrup heist, Quebec 2011-12: about 3,000 t, worth almost 18 million dollars, barrels refilled with water; ringleader 8 years
22. [x] China vs. USA ("Who would win?" part 3), scenario, folder episodes/usa_china, cheeky acted voice
23. [ ] Max Headroom signal hijack, Chicago 1987 (two TV stations in one evening, never solved): mystery in the Cooper style

## Voice (owner's wish, 28 Dec 2026)
Emotional, never on one level: whispering, shouting, laughing, dry lines and a few "mhm"/"hmm". Recorded in one take with an expressive speech model (stage directions in [brackets], one or two cents of free credit per episode), then `acted.py` (cuts, tempo) and `align.py`. In `master()` use `comp=.18, duck=.6` so whispers stay quiet and shouts loud. New episodes: record the voice first, then set CUTS from words.json; `warp.json` is only for changing the voice after rendering.

## Comments (owner's wish, 28 Dec 2026)
Pick topics people argue about. Every episode: one opinion question in the middle, one two-sided question at the end (A or B, no obvious answer), and a pinned comment that takes a side. Never bait with false facts. Best fits, in order: D.B. Cooper style "did he survive?" mysteries; Lustig ("genius or criminal?"); KitKat ("who did it?"); Wheeler ("dumbest robber ever?"); golden toilet ("is it even art?"); China vs. USA.

## Numbers, 29 Dec 2026
YouTube views: Goldsboro 1182 (20 h), Cooper 1176 (23 h), Trump vs. world 566 and rising (15 h), Mona Lisa 89, Antwerp 48, Lego 3 (13 h, hardly shown at all). TikTok average watch time / finished: Trump 16.4 s / 4.8 %, Mona Lisa 14.8 s / 7.1 % (marked "not eligible for the For You feed"), Lego 8.9 s / 1.3 %, Antwerp 4.2 s / 0 %.
Learned: danger, unsolved mysteries and what-if beat plain heists. Lego lost people early even with the new voice. Next: Max Headroom signal hijack 1987 (unsolved). Space uploads at least 5 hours apart.
No on-screen "COMMENT ..." begging texts any more: questions belong in the story. Voice from now on: less serious, teasing, giggling (user request, 29 Dec 2026).

## Numbers, 29 Dec 2026, 18:04 CET (YouTube)
Goldsboro 1179, Cooper 1177, Russia vs. USA 1104 (only about 6.5 h online, fastest so far), Trump vs. world 623, Mona Lisa 88, Antwerp 50, Lego 3. Alcatraz: blocked, reason not known yet (own synthetic music, no songs or clips; possibly a false Content ID claim: Shorts over 1:00 with a claim are blocked worldwide).
Country vs. country goes first from now on. Next: Europe vs. USA, then Max Headroom.

## Rival series ("who would win?"), viewer requests welcome (owner's wish, 29 Dec 2026)
[x] India vs. Pakistan + Bangladesh (episodes/india_2v1), asked for in the comments. National animals instead of leaders.
Rules: rivals as animals or friendly figures; slang in every episode (owner's wish); real, recent victims get one short serious moment; no jokes about running wars (Ukraine/Russia, Israel/Gaza), use harmless rivalries there or skip; no close maps of disputed borders; no insults against a people or a religion.
Ideas, facts still to be checked: Europe vs. USA; Germany vs. France; Argentina vs. England; Greece vs. Turkey; North vs. South Korea; Japan vs. China; Australia vs. New Zealand (funny); Canada vs. Denmark, the whisky war over Hans Island (funny, true).
Alcatraz block explained (29 Dec, 18:26): Content ID claim for the song "Inspiring Violins" over almost the whole video, not in our own mix, probably added in the YouTube app. Rule: never add music on upload, every video is longer than one minute.
[x] USA vs. Europe (episodes/usa_europe): submarine war game 2005 as the hook
User, 29 Dec evening: "keep going, don't ask me, just make the videos" -> pick the next topic yourself, no go-ahead questions. Still never upload anything.
Next: Germany vs. France, then Argentina vs. England (football only), Canada vs. Denmark whisky war, Greece vs. Turkey (food), Australia vs. New Zealand, Max Headroom.
[x] Germany vs. France (episodes/ger_fra): Versailles 1871/1919 as the hook, jet break-up, friendship treaty
[x] Argentina vs. England, football only (episodes/arg_eng): Hand of God as the hook, 1966 carpet, 2026 semi-final 2:1
[x] USA vs. Mexico (episodes/usa_mexico): the stolen wooden leg as the hook, 1848, gold nine days earlier, the river that moved
[on hold] Australia vs. New Zealand (episodes/aus_nzl): voice, scenes, sound done, not rendered (owner prefers war scenarios)
[x] Canada vs. Denmark (episodes/can_den): the whisky war over Hans Island, 1984-2022

## Owner's wish, 30 Dec 2026 (clear format)
Country videos = "if they had a war, who would win?" for countries that are at odds (like Russia vs. USA, China vs. USA). Rounds: soldiers, tanks, air, sea, secret weapon, friends, twist, one short serious line, open question. NOT funny rivalry history (whisky war, underarm ball).
[x] Greece vs. Turkey (episodes/gre_tur)
[x] North vs. South Korea (episodes/nkr_skr): trash balloons and K-pop as the hook
[x] China vs. India (episodes/chn_ind): no guns allowed at the border, the mountain is the final boss
[x] China vs. Japan (episodes/chn_jpn): China took back all the pandas
[x] Morocco vs. Algeria (episodes/mar_alg): lion against fennec, a football match cancelled over a shirt
[x] Egypt vs. Ethiopia (episodes/egy_eth): the Nile dam
[x] Spain vs. Morocco (episodes/esp_mar): the empty rock, World Cup together
[x] UK vs. Argentina (episodes/uk_arg): penguin islands, 1982 part serious
Next: check whether running conflicts are out before choosing more pairs

## Owner's wishes, 31 Dec 2026
Also pair countries that are NOT at odds, as a friendly debate. Viewer request: Russia vs. Japan. Every video gets a strategy part and a partners part.
episodes/kit.py holds the shared rounds (ring, soldiers, stealth jets, flowers, ending).
[x] Russia vs. Japan (episodes/rus_jpn): the peace treaty that was never signed
[x] UK vs. France (episodes/uk_fra): the submarine crash of 2009
[x] Canada vs. Australia (episodes/can_aus): the Emu War, one king for both
[x] Germany vs. Japan (episodes/ger_jpn): early and late trains, America against America
Owner's wish, 31 Dec afternoon (reference video: map with the countries filled with their flags): show the countries on a MAP in every country video. episodes/geomap.py = 3D board-game map, flags as slabs, figures and numbers on top, camera flies from country to country. First used in Germany vs. Japan.
Owner, 31 Dec evening: Germany vs. Japan is the favourite so far -> this is the FIXED style for every new country video: 3D flag map for the rounds, strategy flight over the map, partners lighting up on the map, funny scenes in between, slang, strategy + partners.
[x] Brazil vs. Argentina (episodes/bra_arg)

## Work list, 31 Dec 2026 (owner: "make a list and work through it, there are many countries"; all with the 3D map)
1. [x] Brazil vs. Argentina
2. [x] Romania vs. Canada (owner's request)
3. [x] Italy vs. Spain
4. [x] Poland vs. Germany
5. [x] USA vs. Canada
6. [x] Turkey vs. Germany
7. [x] Sweden vs. Norway
8. [x] Mexico vs. Brazil
9. [x] Australia vs. Indonesia
10. [x] Egypt vs. Turkey
11. [x] South Korea vs. Germany
12. [x] Netherlands vs. Belgium
13. [later] Nigeria vs. South Africa (skipped on 1 Jan 2027: real violence against migrants and a diplomatic row in 2026; ask the owner first)
14. [x] Portugal vs. Spain
15. [x] Switzerland vs. Austria
16. [x] India vs. Japan
17. [x] Chile vs. Peru
18. [x] Vietnam vs. Thailand (checked 1 Jan 2027: no dispute between the two; ceasefire with Cambodia holds for a year; no jokes about Cambodia)
19. [x] UK vs. Germany
20. [x] Finland vs. Sweden
21. [x] Italy vs. France (replaces 13)
Skip while a real war or fighting between the two is going on; check that before each one.
Learned from a comment (31 Dec): when a line is about everyone, say "soldier" and not one nationality.
Check every take: the voice once invented a whole extra round (Italy vs. Spain, "A109"); always compare the transcript with the script and cut extra parts out of take.wav.

## Work list 2, 1 Jan 2027 (same rules, same map style; viewer and owner wishes always go first; check facts and current news before each one)
1. [x] USA vs. UK (the Pig War of 1859: a whole crisis over one pig)
2. [x] France vs. Spain (Pheasant Island changes its owner every six months)
3. [x] Norway vs. Finland (Norwegians wanted to give Finland a mountain top as a present)
4. [x] Brazil vs. Portugal (the capital of Portugal once moved to Rio)
5. [x] Denmark vs. Sweden
6. [x] USA vs. Japan
7. [x] Mexico vs. Argentina
8. [x] Australia vs. UK
9. [x] Greece vs. Italy
10. [x] Malaysia vs. Singapore
11. [x] Poland vs. Czechia (Poland moved into a Czech chapel by mistake in 2020)
12. [x] Germany vs. Austria

## Work list 3, 2 Jan 2027 (same rules, same map style; viewer and owner wishes always go first; check facts and current news before each one)
1. [x] Iceland vs. UK (the Cod Wars: no army, still won three times, over fish)
2. [x] Netherlands vs. Germany (one shared tank battalion, a country that floods itself)
3. [x] South Korea vs. Japan (strawberry beef, 13 ships against 100+)
4. [x] Nigeria vs. Ghana (jollof rice)
5. [x] France vs. USA (freedom fries, the Statue of Liberty, 1781)
6. [x] Hungary vs. Romania (400 fans in the wrong city, the cube, Dracula, 1989)
7. [x] Philippines vs. Indonesia (zero crime during a boxing match, karaoke, fake ghosts, 1996)
8. [x] Ireland vs. New Zealand (the official wizard, missing on the map, zero jets, sheep, fishermen, Messines 1917)

## Work list 4, from 2 Jan 2027 (same rules, same map style; viewer and owner wishes always go first; check facts and current news before each one)
1. [in work] Poland vs. Italy (ketchup on pizza, dinner as a weapon, the two anthems, Queen Bona, Monte Cassino)
2. [ ] Norway vs. UK
3. [ ] Canada vs. France
4. [ ] Spain vs. Germany
5. [ ] Brazil vs. Germany
6. [ ] Jamaica vs. Cuba
7. [ ] Australia vs. Japan
8. [ ] Kenya vs. Ethiopia (running only, if the news allows it)
