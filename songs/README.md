# Songs: 60-second 3D music videos

One video per artist, exactly 60 s, 16:9, 1080p/24. Cartoon fan art, built with Blender (`bpy`, Cycles).

| file | job |
|---|---|
| `artists.py` | one entry per artist: look, colours, tempo, shot order, words |
| `hero.py` | characters and sets |
| `shots_mv.py` | shot library |
| `mvrender.py <artist> prev\|full [shot…]` | renders frames |
| `mvbeat.py <artist>` | own placeholder instrumental in the song's tempo |
| `mvpost.py <artist>` | grade, 3D words, final MP4 |
| `queue.sh <artist…>` | all of the above; can be restarted, finished frames are kept |

Needs `pip install bpy opencv-python-headless scipy soundfile pillow` and `ffmpeg`.
Results go to `out/<artist>.mp4` (not in git).

No original recording and no original lyrics are included. Add the original sound inside TikTok.
