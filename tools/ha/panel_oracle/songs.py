"""Слова песни и обложка для экрана MEDIA панели.

Панель спрашивает по MQTT (…/media/ask), ответ идёт частями в …/media/song: картинка уже маленькая, RGB565, а строки
уже со временем. Наружу уходят только исполнитель и название: слова ищутся в LRCLIB, обложка в каталоге Apple; картинку
самого плеера отдаёт Home Assistant.

Часть: b"M1", вид ("A" картинка, "L" слова, "N" конец), флаги, номер вопроса u32, всего байт u16, место u16, данные.
Флаги: A 1 = не обложка, а знак станции; L 1 = время строк примерное; N 1 = нет картинки, 2 = нет слов.
Слова: "<десятые доли секунды>\t<строка>\n".
"""
import asyncio
import difflib
import io
import json
import re
import struct
import unicodedata

PART = 1700                  # у панели буфер MQTT 2048 байт вместе с именем темы
MOST = 9000                  # байт слов
AGENT = {"User-Agent": "matrix-media/1.0"}
LYRICS = "https://lrclib.net/api/"
COVERS = "https://itunes.apple.com/search"


def split(artist, title, radio):
    """Станция присылает «Исполнитель - Песня» одной строкой, а на месте исполнителя стоит её имя."""
    if (radio or not artist) and " - " in title:
        artist, title = title.split(" - ", 1)
    elif not artist:
        return "", ""                                       # имя станции или передачи, не песня
    return artist.strip(), clean(title)


def clean(title):
    t = re.sub(r"\s*[\(\[][^)\]]*(feat|ft\.|official|video|audio|remaster|version|edit|live|mono|stereo)[^)\]]*[\)\]]", "", title, flags=re.I)
    t = re.sub(r"\s+-\s+[^-]*(remaster|version|edit|live|mono|stereo)[^-]*$", "", t, flags=re.I)
    return re.sub(r"\s+(feat\.|ft\.).*$", "", t, flags=re.I).strip() or title.strip()


def plain(s):
    s = unicodedata.normalize("NFKD", (s or "").lower().replace("ё", "е").replace("&", " and "))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\b(the|and)\b|[\W_]+", " ", s).split()


def alike(a, b):
    a, b = " ".join(plain(a)), " ".join(plain(b))
    if not a or not b:
        return 0.0
    if a in b or b in a:
        return 1.0 if min(len(a), len(b)) > 3 or a == b else 0.5
    return difflib.SequenceMatcher(None, a, b).ratio()


def cyrillic(s):
    return bool(re.search("[а-яё]", s or "", re.I))


def same(artist, title, a, t):
    """Та ли песня. Имя исполнителя каталоги пишут и латиницей («Kino»): тогда решает название."""
    if alike(title, t) < 0.8:
        return False
    return alike(artist, a) >= 0.6 or (cyrillic(artist) != cyrillic(a) and cyrillic(title))


def timed(lrc):
    out = []
    for line in lrc.splitlines():
        marks = re.findall(r"\[(\d+):(\d+(?:\.\d+)?)\]", line)
        text = re.sub(r"\[[^\]]*\]|<[^>]*>", "", line).strip()
        out += [(int(int(m) * 600 + float(s) * 10), text) for m, s in marks]
    return sorted(out, key=lambda x: x[0])


def spread(text, seconds):
    """Слова без времени: ровно по песне, с запасом на вступление и конец."""
    rows = [r.strip() for r in text.splitlines() if r.strip()]
    seconds = seconds or 200
    a, b = seconds * .07, seconds * .93
    return [(int((a + (b - a) * i / max(1, len(rows))) * 10), r) for i, r in enumerate(rows)]


def pack(rows):
    out, size = [], 0
    for t, text in rows:
        line = ("%d\t%s\n" % (max(0, t), text.replace("\t", " ")[:200])).encode()
        if size + len(line) > MOST:
            break
        out.append(line)
        size += len(line)
    return b"".join(out)


def choose(found, artist, title, seconds):
    """Из найденного: та же песня, лучше со временем строк, лучше той же длины."""
    good = [x for x in found if (x.get("syncedLyrics") or x.get("plainLyrics")) and same(artist, title, x.get("artistName"), x.get("trackName"))]
    if not good:
        return None
    return min(good, key=lambda x: (not x.get("syncedLyrics"), abs((x.get("duration") or 0) - seconds) if seconds else 0))


def picture(data, w):
    from PIL import Image
    im = Image.open(io.BytesIO(data))
    im.draft("RGB", (w * 2, w * 2))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        im = Image.alpha_composite(Image.new("RGBA", im.size, (0, 0, 0, 255)), im)
    im = im.convert("RGB")
    side = min(im.size)
    x, y = (im.width - side) // 2, (im.height - side) // 2
    im = im.crop((x, y, x + side, y + side)).resize((w, w), Image.LANCZOS)
    rgb = im.tobytes()
    return b"".join(struct.pack("<H", (rgb[i] >> 3) << 11 | (rgb[i + 1] >> 2) << 5 | rgb[i + 2] >> 3) for i in range(0, len(rgb), 3))


def parts(number, kind, flags, data):
    for at in range(0, max(1, len(data)), PART):
        yield b"M1" + kind + bytes([flags]) + struct.pack("<IHH", number, len(data), at) + data[at:at + PART]


class Songs:
    """get(url, params) -> bytes или None; image(player) -> bytes или None; send(topic, bytes); job(f, *a) в другом потоке."""

    def __init__(self, get, image, send, job, log=lambda *_: None):
        self.get, self.image, self.send, self.job, self.log = get, image, send, job, log
        self.known = {}          # (исполнитель, песня) -> (слова, флаг, адрес обложки)
        self.busy = {}           # тема -> задача: новый вопрос отменяет прежний

    async def _json(self, url, params):
        data = await self.get(url, params)
        try:
            return json.loads(data) if data else None
        except ValueError:
            return None

    async def words(self, artist, title, seconds):
        q = {"artist_name": artist, "track_name": title}
        one = await self._json(LYRICS + "get", {**q, "duration": seconds}) if seconds else None
        found = [one] if isinstance(one, dict) else []
        if not choose(found, artist, title, seconds):
            more = await self._json(LYRICS + "search", q)
            found += [x for x in more if isinstance(x, dict)] if isinstance(more, list) else []
        x = choose(found, artist, title, seconds)
        if not x:
            return b"", 0
        rows = timed(x["syncedLyrics"]) if x.get("syncedLyrics") else []
        return (pack(rows), 0) if rows else (pack(spread(x.get("plainLyrics") or "", x.get("duration") or seconds)), 1)

    async def cover(self, artist, title):
        d = await self._json(COVERS, {"term": artist + " " + title, "entity": "song", "limit": 8})
        for x in (d or {}).get("results", []):
            if same(artist, title, x.get("artistName"), clean(x.get("trackName") or "")) and str(x.get("artworkUrl100", "")).startswith("https://"):
                return x["artworkUrl100"].replace("100x100", "200x200")
        return ""

    async def answer(self, topic, ask):
        number, w = int(ask["id"]) & 0xFFFFFFFF, max(16, min(64, int(ask.get("w", 46))))
        radio, seconds = bool(ask.get("radio")), max(0, int(ask.get("dur") or 0))
        artist, title = split(str(ask.get("artist") or "")[:120], str(ask.get("title") or "")[:160], radio)
        words, rough, url = b"", 0, ""
        if artist and title:
            key = (artist, title)
            if key not in self.known:
                got = await asyncio.gather(self.words(artist, title, seconds), self.cover(artist, title))
                self.known[key] = (*got[0], got[1])
                while len(self.known) > 60:
                    self.known.pop(next(iter(self.known)))
            words, rough, url = self.known[key]
        if words:
            await self._out(topic, number, b"L", rough, words)
        px, sign = b"", 0
        own = None
        if not radio and ask.get("player"):
            px = await self._picture(await self.image(ask["player"]), w)
        if not px and url:
            px = await self._picture(await self.get(url, None), w)
        if not px and radio and ask.get("player"):
            px, sign = await self._picture(await self.image(ask["player"]), w), 1
        if px:
            await self._out(topic, number, b"A", sign, px)
        await self._out(topic, number, b"N", (0 if px else 1) | (0 if words else 2), b"")

    async def _picture(self, data, w):
        if not data:
            return b""
        try:
            return await self.job(picture, data, w)
        except Exception as e:                               # чужая картинка бывает любой
            self.log("songs: картинка не читается: %s", type(e).__name__)
            return b""

    async def _out(self, topic, number, kind, flags, data):
        for p in parts(number, kind, flags, data):
            await self.send(topic, p)
            await asyncio.sleep(.03)                         # панель берёт их по одной за кадр

    def heard(self, topic, payload, spawn):
        """Вопрос панели. topic кончается на /ask."""
        try:
            ask = json.loads(payload)
            if ask.get("v") != 1 or not isinstance(ask.get("id"), int):
                return
        except (ValueError, AttributeError):
            return
        to = topic[:-3] + "song"
        old = self.busy.pop(to, None)
        if old and not old.done():
            old.cancel()
        self.busy[to] = spawn(self._safe(to, ask))

    async def _safe(self, to, ask):
        try:
            await self.answer(to, ask)
        except asyncio.CancelledError:
            raise
        except Exception as e:
            self.log("songs: %s", type(e).__name__)


async def start(hass, entry, session, log):
    """Подписка в Home Assistant; живёт до перезагрузки интеграции."""
    import aiohttp
    from homeassistant.components import mqtt

    async def get(url, params):
        try:
            async with session.get(url, params={k: str(v) for k, v in params.items()} if params else None, headers=AGENT,
                                   timeout=aiohttp.ClientTimeout(total=12)) as r:
                if r.status != 200:
                    return None
                data = bytearray()                          # read() отдаёт только то, что уже пришло: читаем до конца
                async for chunk in r.content.iter_chunked(65536):
                    data += chunk
                    if len(data) > 4_000_000:
                        return None
                return bytes(data)
        except (aiohttp.ClientError, asyncio.TimeoutError, ValueError):
            return None

    async def image(player):
        part = hass.data.get("media_player")
        e = part.get_entity(player) if part and str(player).startswith("media_player.") else None
        try:
            return (await asyncio.wait_for(e.async_get_media_image(), 12))[0] if e else None
        except Exception:                                    # картинка чужой интеграции: нет, значит нет
            return None

    async def send(topic, data):
        await mqtt.async_publish(hass, topic, data, 0, False)

    s = Songs(get, image, send, hass.async_add_executor_job, log)

    def on(msg):
        s.heard(msg.topic, msg.payload, lambda c: entry.async_create_background_task(hass, c, "panel_oracle song"))
    from homeassistant.core import callback
    if not await mqtt.async_wait_for_mqtt_client(hass):
        log("songs: MQTT не готов")
        return
    entry.async_on_unload(await mqtt.async_subscribe(hass, "nickoscope_matrix/+/media/ask", callback(on), 0, "utf-8"))
