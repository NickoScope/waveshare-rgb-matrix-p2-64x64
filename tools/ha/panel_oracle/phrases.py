"""Новый экран на панели сам получает фразы Алисы: «Алиса, агент, включи снегопад».

Имя: из списка screens.NAMES, а нового экрана из него самого (строка «-- @name.ru»), нет и её: читаем латиницу по-русски. Фразы
всех экранов пишутся в свой файл пакетов; в matrix_panel.yaml остались часы, яркость, громкость и прочее. Экран удалили, и его фразы уходят. Без Home Assistant."""
import asyncio
import re

from . import screens

EVERY = 20
HEAD = "# Составляет мост panel_oracle сам, по экранам панели. Руками не править: перепишет.\nyandex_station_intents:\n  intents:\n"
CYR = dict(shch="щ", sch="щ", zh="ж", ch="ч", sh="ш", kh="х", ts="ц", yu="ю", ya="я", yo="ё", a="а", b="б", c="к", d="д", e="е", f="ф", g="г", h="х", i="и", j="дж",
           k="к", l="л", m="м", n="н", o="о", p="п", q="к", r="р", s="с", t="т", u="у", v="в", w="в", x="кс", y="ы", z="з")
MOST = 4                      # фраз на один сценарий, больше Яндекс не берёт


def russian(latin):
    """SNEGOPAD -> снегопад."""
    t, out = latin.lower().replace("_", " "), ""
    while t:
        n = next((n for n in (4, 3, 2, 1) if t[:n] in CYR), 0)
        c = "й" if t[:n] == "y" and out[-1:] in "аеиоуыэюя" and out else CYR[t[:n]] if n else t[0]
        out, t = out + c, t[n or 1:]
    return out


def clean(name):
    """Только слова, которые можно сказать: без знаков и латиницы, до пяти слов. Пусто: не годится."""
    w = re.sub(r"[^а-яё0-9 ]+", " ", (name or "").lower()).split()
    return " ".join(w) if w and len(w) <= 5 and not re.search(r"[a-z]", (name or "").lower()) else ""


PLURAL = {"поезда", "города", "острова", "облака", "дома", "глаза", "зеркала", "колеса", "письма", "окна", "крылья", "часа"}
SMALL = {"с", "со", "в", "во", "на", "из", "под", "над", "у", "к", "без", "для", "агента"}


def whom(name):
    """«включи» кого, что: биржу, бегущую строку, даму с собачкой; но поезда и луна-парк как есть."""
    w = name.split()
    k = 0
    while k < len(w) - 1 and w[k][-2:] in ("ая", "яя"):
        w[k] = w[k][:-2] + {"ая": "ую", "яя": "юю"}[w[k][-2:]]
        k += 1
    if w[k][-1] in "ая" and len(w[k]) > 3 and w[k] not in PLURAL and (k == len(w) - 1 or w[k + 1] in SMALL):
        w[k] = w[k][:-1] + {"а": "у", "я": "ю"}[w[k][-1]]
    return " ".join(w)


def names(page, titles):
    """Как можно назвать экран, лучшее первым. Имя занято другим экраном: следующее, а там и номер."""
    ours = screens.NAMES.get(page, "").split("|")[0]         # к этим именам хозяин уже привык
    out = [x for x in dict.fromkeys(map(clean, (ours, titles.get(page), russian(page)))) if x]
    return out + ["%s %s" % (x, n) for n in ("два", "три", "четыре", "пять") for x in out[:1]]


def alike(a, b):
    a, b = a.split(), b.split()
    return len(a) == len(b) and all(screens.same(x, y) for x, y in zip(a, b))


def plan(options, titles, covered, taken):
    """{страница: (имя, [фразы])} для экранов, у которых своих фраз ещё нет."""
    taken, out, used = {x.lower() for x in taken}, {}, []
    for page in sorted(options, key=lambda p: (p not in screens.NAMES, p)):
        if page in covered or page in screens.NEVER or not page.strip():
            continue
        name = next((x for x in names(page, titles) if not any(alike(x, y) for y in used)), None)
        if not name:
            continue
        said = [x for x in dict.fromkeys(["Панель " + name, "Агент включи " + whom(name), "Агент покажи " + whom(name), "Агент " + name]) if x.lower() not in taken]
        if not said:
            continue
        used.append(name)
        taken |= {x.lower() for x in said}
        out[page] = (name, said[:MOST])
    return out


def package(made):
    o = HEAD
    for page, (_, said) in made.items():
        o += "    %s:\n" % said[0]
        if said[1:]:
            o += "      extra_phrases:\n" + "".join("        - %s\n" % x for x in said[1:])
        o += "      action:\n        action: select.select_option\n        target:\n          entity_id: %s\n        data:\n          option: \"%s\"\n" % (screens.CHOOSE, page)
    return o if made else "# Составляет мост panel_oracle: экранов нет.\n"


def spoken(text):
    """Фразы, которые уже заняты, и страницы, у которых они есть: из готового файла."""
    said = re.findall(r"^    ([А-ЯЁа-яё][^:\n]*):\s*$", text, re.M) + re.findall(r"^        - ([А-ЯЁа-яё].*?)\s*$", text, re.M)
    return said, set(re.findall(r'option: "([^"]+)"', text))


class Phrases:
    def __init__(self, options, title, read, write, reload, log=lambda *_: None, sleep=asyncio.sleep):
        # options() -> список экранов; title(имя) -> «Снегопад» или None; read() -> тексты файлов с фразами; write(текст) -> изменилось ли
        self.options, self.title, self.read, self.write, self.reload, self.log, self.sleep = options, title, read, write, reload, log, sleep
        self.titles, self.last, self.done, self.calm = {}, None, None, 0

    async def look(self):
        now = tuple(sorted(self.options() or ()))
        if not now or now == self.done:
            return False
        self.calm = self.calm + 1 if now == self.last else 0
        self.last = now
        if self.calm < 2:                          # список ещё меняется: ставят несколько экранов подряд или панель запускается
            return False
        texts = [spoken(t) for t in await self.read()]
        covered = set().union(*(c for _, c in texts))
        for page in now:
            if page not in covered and page not in self.titles and page not in screens.NEVER and page not in screens.NAMES:
                self.titles[page] = await self.title(page)
                await self.sleep(1.5)                  # панель не любит, когда файлы просят подряд
        self.titles = {k: v for k, v in self.titles.items() if k in now}
        made = plan(now, self.titles, covered, [x for s, _ in texts for x in s])
        screens.EXTRA.clear()
        screens.EXTRA.update({p: n for p, (n, _) in made.items() if p not in screens.NAMES})
        if await self.write(package(made)):
            self.log("phrases: %s" % ", ".join("%s = %s" % (p, n) for p, (n, _) in made.items()))
            await self.reload()
        self.done = now
        return True

    async def run(self):
        while True:
            try:
                await self.look()
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001  панель занята или перезапускается: в следующий раз
                self.log("phrases: %s" % type(e).__name__)
            await self.sleep(EVERY)
