# 👑 Steal a Goof

Ein Roblox-Spiel für 8 Spieler: Klau verrückte Figuren („Goofs“) aus sechs bewachten Zonen, bring sie in deine Basis,
verdiene Münzen und werde die Nummer 1. Texte gibt es auf Deutsch und Englisch, je nach Roblox-Sprache des Spielers.

## Starten

1. Roblox Studio auf einem PC oder Mac installieren.
2. `StealAGoof.rbxl` öffnen.
3. Oben auf **Play** drücken. Die Welt wird erst beim Start gebaut, vorher ist sie leer.

## Veröffentlichen

1. In Studio: **File → Publish to Roblox**.
2. **File → Game Settings → Security → Enable Studio Access to API Services** einschalten, wenn auch in Studio gespeichert werden soll.
   Im echten Spiel klappt das Speichern von allein.
3. Im Creator Hub die Server-Größe auf **8** stellen, es gibt genau 8 Basen.
4. `bilder/icon.png` und `bilder/thumbnail.png` hochladen.
5. Den Fragebogen zur Altersfreigabe ausfüllen und das Spiel auf öffentlich stellen.

## Was drin ist

- **Rangliste:** Nummer 1 trägt eine Krone, bekommt 15 % mehr Münzen und wird allen angesagt. Jeder sieht, wie viel 🏆 zum nächsten Platz fehlt.
- **Weltrangliste:** jede Woche neu, die besten drei stehen als Statuen auf dem Podest, die Top 100 bekommen 💎.
- **30 Ränge** von Anfänger bis Mythisch, danach Sterne ohne Ende. Jeder Aufstieg gibt eine Belohnung.
- **Aufholjagd:** Wer hinten liegt, bekommt etwas mehr 🏆, damit das Rennen spannend bleibt.
- **3 Tagesquests**, Bonus für alle drei, Login-Belohnung. Ein verpasster Tag löscht die Serie nicht.
- **Raub unter Spielern** mit Schild, Klatsch-Handschuh, Versicherung und Rache. Neulinge sind geschützt.
- **4 Events** im Wechsel: Goldrausch, doppelter Ruhm, müde Wächter, Meteor.
- **24 Goofs**, Gold/Neon/Regenbogen, Upgrades, Neustart, 8 Spuren, Codes (`RELEASE`, `GOOFY`, `NUMBER1`).
- Nichts kostet Robux.

## Ändern

Alle Zahlen, Goofs, Preise und Codes stehen in `src/shared/Config.luau`, alle Texte in `src/shared/Strings.luau`.
Danach neu bauen: `rojo build default.project.json -o StealAGoof.rbxl`

## Tests

Mit [Lune](https://github.com/lune-org/lune), aus diesem Ordner:

- `lune run tests/logic`: Regeln, Texte und ob man jedem Wächter bei dem Tempo auf dem Schild entkommt
- `lune run tests/sim`: der echte Server mit zwei Testspielern, vom ersten Goof bis zum Wochenwechsel
- `lune run tests/client <Ordner>`: der echte Client, alle Fenster, Knöpfe und Meldungen
- `lune run tests/pace`: wie schnell ein fleißiger Spieler vorankommt

Die Tests ersetzen Roblox durch einen Nachbau. Sound, Physik und das Aussehen in Roblox prüft man in Studio.
