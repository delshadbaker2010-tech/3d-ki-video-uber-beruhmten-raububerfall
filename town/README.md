# BaboToons – „In this town …“

Senkrechte Kurzgeschichten (1080x1920) mit fester Hauptfigur: **Captain**, der Junge mit Papierhut und Streifenpulli, erzählt jede Folge aus seiner Sicht.

| Folge | Datei | Inhalt |
|---|---|---|
| 1 | `forget.py` | Wer vergessen wird, verschwindet |
| 2 | `gta.py` | Alle spielen GTA 6, außer Captain |
| 3 | `power.py` | Alle bekommen Superkräfte, außer Captain |
| 4 | `six.py` | Niemand darf 6-7 sagen |
| 5 | `house.py` | Jeden Morgen verschwindet ein Haus |
| 6 | `future.py` | Jeder bekommt eine Nachricht aus der Zukunft |
| 7 | `truth.py` | Niemand darf die Wahrheit sagen |
| 8 | `black.py` | Der Bösewicht rettet die Stadt |
| 9 | `window.py` | Niemand darf nachts aus dem Fenster sehen |
| 10 | `secret.py` | Alle kennen ein Geheimnis, nur Captain nicht |
| 11 | `thought.py` | Captain hört Gedanken |
| 12 | `name.py` | Niemand darf seinen Namen sagen |
| 13 | `deed.py` | Jede gute Tat schenkt einen Tag |
| 14 | `invis.py` | Mit 18 wird man unsichtbar |
| 15 | `dream.py` | Jeder Traum wird am Morgen wahr |
| 16 | `task.py` | Jeder bekommt eine geheime Aufgabe |

Je Folge: `<name>.py` (Text, Musikstimmung, Geräusche) und `<name>_shots.py` (Szenen).

1. `python3 voice.py <name> <kokoro-ordner> <asr-ordner>` – Stimmen und Wortzeiten
2. `python3 render.py <name> prev`, dann `python3 sheet.py <name> bild.jpg 0 15` – Vorschau
3. `bash queue.sh <name>` – alle Bilder rechnen (kann fortgesetzt werden)
4. `python3 sound.py <name>` – eigene Musik und Geräusche
5. `python3 post.py <name>` – Farben, Untertitel, `out/<name>.mp4`

Mehrere Folgen: Namen in `out/list.txt`, dann `bash chain.sh`. Einen Satz neu sprechen: `patchline.py`. Fertiges Video prüfen: `check.py`.

`town.py`: Figuren und Orte. Schrift: Fredoka (OFL).

## Zweite Fassung (neue Stimme, Regie, Memes)
- `voices.sh <tts> <asr> <story…>` spricht die Geschichten (freie Supertonic-Stimme, Gefühle aus `EMO`), `patchline.py` spricht einen Satz neu
- `direct.py` Regie: Nahaufnahmen, Kamerafahrten, Blicke; pro Geschichte steuerbar mit `KEEP` (kein Schnitt auf das Gesicht) und `STILL` (ruhige Kamera) in `<story>_shots.py`
- `memes.py` eigene Block-Figuren der Memes, `DUCK` in `<story>.py` = versteckte Ente
- `prevs.sh <story>` Vorschau, dann `out/<story>/ready` anlegen; `chain.sh` rechnet alle Geschichten aus `out/list.txt`; `fin.sh <story>` macht Ton, Untertitel und das fertige MP4
