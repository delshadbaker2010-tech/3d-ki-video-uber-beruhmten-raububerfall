# BaboToons – „In this town …“

Senkrechte Kurzgeschichten (1080x1920) mit fester Hauptfigur: **Captain**, der Junge mit Papierhut und Streifenpulli, erzählt jede Folge aus seiner Sicht.

| Folge | Datei | Inhalt |
|---|---|---|
| 1 | `forget.py` | Wer vergessen wird, verschwindet |
| 2 | `gta.py` | Alle spielen GTA 6, außer Captain |

Je Folge: `<name>.py` (Text, Musikstimmung, Geräusche) und `<name>_shots.py` (Szenen).

1. `python3 voice.py <name> <kokoro-ordner> <asr-ordner>` – Stimmen und Wortzeiten
2. `python3 render.py <name> prev`, dann `python3 sheet.py <name> bild.jpg 0 15` – Vorschau
3. `bash queue.sh <name>` – alle Bilder rechnen (kann fortgesetzt werden)
4. `python3 sound.py <name>` – eigene Musik und Geräusche
5. `python3 post.py <name>` – Farben, Untertitel, `out/<name>.mp4`

`town.py`: Figuren und Orte. Schrift: Fredoka (OFL).
