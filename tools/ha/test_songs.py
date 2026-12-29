#!/usr/bin/env python3
"""panel_oracle/songs.py без сети: каталоги подменены.   python3 tools/ha/test_songs.py"""
import asyncio, json, pathlib, struct, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "panel_oracle"))
import songs

bad = []
def ok(c, what):
    print(("ok   " if c else "FAIL ") + what); c or bad.append(what)

ok(songs.split("Riviera Radio", "sombr - 12 to 12", True) == ("sombr", "12 to 12"), "станция: исполнитель и песня из одной строки")
ok(songs.split("", "Riviera Radio", True) == ("", ""), "имя станции не песня")
ok(songs.split("Queen", "Bohemian Rhapsody - Remastered 2011", False) == ("Queen", "Bohemian Rhapsody"), "хвост «Remastered» снят")
ok(songs.split("A", "Song (feat. B) [Official Video]", False)[1] == "Song", "скобки сняты")
ok(songs.same("Кино", "Звезда по имени Солнце", "Kino", "Звезда по имени Солнце"), "исполнитель латиницей, песня та же")
ok(not songs.same("Кино", "Группа крови", "Kino", "Звезда по имени Солнце"), "другая песня не подходит")
ok(not songs.same("Queen", "Under Pressure", "Queen", "Bohemian Rhapsody"), "тот же исполнитель, другая песня")
ok(songs.timed("[00:16.10]а\n[01:02.5][02:00]б\n[ar:x]\n") == [(161, "а"), (625, "б"), (1200, "б")], "время строк, и две метки у одной")
rows = songs.spread("а\n\nб\nв", 100)
ok([r[1] for r in rows] == ["а", "б", "в"] and 60 < rows[0][0] < rows[1][0] < rows[2][0] < 930, "слова без времени разложены по песне")
ok(len(songs.pack([(i, "я" * 300) for i in range(100)])) <= songs.MOST, "слова не длиннее предела")
p = list(songs.parts(7, b"A", 1, bytes(4232)))
ok(len(p) == 3 and all(len(x) <= 12 + songs.PART for x in p) and struct.unpack("<IHH", p[1][4:12]) == (7, 4232, songs.PART) and p[0][:4] == b"M1A\x01", "части с местом каждой")
ok(len(list(songs.parts(7, b"N", 3, b""))) == 1, "конец одной частью")

FOUND = [{"artistName": "Other", "trackName": "Black Magic", "syncedLyrics": "[00:01.00]no"},
         {"artistName": "Little Mix", "trackName": "Black Magic", "duration": 300, "plainLyrics": "a\nb"},
         {"artistName": "Little Mix", "trackName": "Black Magic", "duration": 211, "syncedLyrics": "[00:00.40]one\n[00:03.00]two"}]
asked = []
async def get(url, params):
    asked.append((url, params))
    if url.endswith("/get"): return None
    if url.endswith("/search") and "lrclib" in url: return json.dumps(FOUND).encode()
    if "itunes" in url: return json.dumps({"results": [{"artistName": "Little Mix", "trackName": "Black Magic", "artworkUrl100": "https://x/100x100bb.jpg"}]}).encode()
    return b"picture" if url == "https://x/200x200bb.jpg" else None
async def image(player): return None
async def job(f, *a): return bytes(2 * 46 * 46)        # картинку здесь не разбираем

async def run(ask):
    out = []
    async def send(topic, data): out.append((topic, data))
    s = songs.Songs(get, image, send, job)
    await s.answer("p/song", ask)
    return s, out

s, out = asyncio.run(run({"v": 1, "id": 9, "artist": "Little Mix", "title": "Black Magic", "dur": 211, "radio": False, "player": "media_player.x", "w": 46}))
kinds = [d[2:3] for _, d in out]
ok(kinds == [b"L"] + [b"A"] * 3 + [b"N"] and out[-1][1][3] == 0, "слова, обложка тремя частями, конец")
ok(out[0][1][12:] == b"4\tone\n30\ttwo\n" and out[0][1][3] == 0, "взяты строки со временем той же песни")
ok(all(set(p or {}) <= {"artist_name", "track_name", "duration", "term", "entity", "limit"} for _, p in asked), "наружу только исполнитель, название и длина")
n = len(asked)
asyncio.run(s.answer("p/song", {"v": 1, "id": 10, "artist": "Little Mix", "title": "Black Magic", "radio": False}))
ok(len(asked) == n + 1, "та же песня второй раз: каталоги не спрашиваются, только картинка")
_, out = asyncio.run(run({"v": 1, "id": 11, "artist": "", "title": "Riviera Radio", "radio": True}))
ok([d[2:4] for _, d in out] == [b"N\x03"], "нет песни: один ответ «ничего нет»")
got = []
s = songs.Songs(get, image, None, job)
s.heard("a/b/media/ask", "not json", got.append); s.heard("a/b/media/ask", json.dumps({"v": 2, "id": 1}), got.append)
ok(not got, "чужое и битое пропущено")
print("test_songs:", "failed" if bad else "all well"); sys.exit(bool(bad))
