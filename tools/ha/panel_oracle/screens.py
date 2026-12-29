"""«Включи экран аквариум»: узнать экран по словам сразу, без вопроса к Claude. Не узнали: просьба идёт Оракулу."""
import asyncio
import difflib
import re

VERBS = set("включи включить покажи показать открой открыть запусти запустить поставь поставить переключи переключить переключись "
            "перейди перейти верни вернуть вернись вернуться".split())
SCREEN = {"экран", "экрана", "экране", "страницу", "страница", "страницы", "заставку", "заставка"}
FILL = {"на", "мне", "нам", "пожалуйста", "панель", "панели", "с", "со", "к", "про", "ка", "снова", "опять", "теперь", "сейчас"}
# Без слова «экран» эти просьбы могут значить другое: «включи музыку» и «включи радио» решает Оракул.
ONLY_SCREEN = {"MEDIA", "RADIO", "PHOTO", "AGENT", "VISUALIZER"}
NAMES = {
    "CLOCK": "часы|главный|домой|обычные часы", "AQUARIUM": "аквариум", "AUTUMN": "осень|осенний", "AVIARADAR": "авиарадар|авиа радар|радар самолетов|самолеты",
    "CALENDAR": "календарь", "CANNES": "канны|каннский", "CHASY MARTA": "часы марта|часы марты|марта", "DAYVIEW": "день|мой день", "FAMILY PORTRAIT": "семейный портрет|портрет семьи",
    "FLIP DOT CLOCK": "флип дот|блинкерные часы", "FLIP WALL CLOCK": "перекидные часы|настенные часы", "FOOTBALL CLOCK": "футбол|футбольные часы", "GOLF CLOCK": "гольф|часы гольф",
    "GOLF OLD COURSE": "олд корс|гольф олд корс", "GOLF PESTOVO": "пестово|гольф пестово", "KINETIC DIGITS LED": "кинетические часы|кинетические цифры",
    "LADY RED HAT": "дама в красной шляпе|красная шляпа", "LADY WITH DOG": "дама с собачкой|дама собачкой", "LAS VEGAS": "лас вегас|вегас", "LASER CLOCK": "лазерные часы|лазер",
    "LASER CLOCK GREEN": "зеленые лазерные часы|зеленый лазер", "LIVING OCEAN": "океан|живой океан", "MINECRAFT": "майнкрафт", "NEWYEAR CANNES": "новый год|новогодний|новогодние канны|новогодний канны",
    "OCEANARIUM": "океанариум", "RADAR": "радар", "RADIO": "радио", "ROOM LIVE": "комната", "ROOM RADAR": "радар комнаты", "SENSE PHOTOS": "снимки|фотографии", "SHOWREEL": "шоурил|показ",
    "SNAKE CLOCK": "змейка|часы змейка", "SNOOKER CLOCK": "снукер|часы снукер", "TETRIS CLOCK": "тетрис|часы тетрис", "WORLD CLOCK": "мировые часы|мировое время",
    "FLIGHTS": "рейсы|табло|табло рейсов|аэропорт", "TRAINS": "поезда|электрички", "MARKETS": "биржа|рынки|рынок", "TICKER": "бегущая строка|котировки", "PORTFOLIO": "портфель",
    "HOLDINGS": "акции|мои акции", "YACHTS": "яхты|корабли|суда", "MEDIA": "музыка|плеер", "AGENT": "агент|оракул", "PHOTO": "фото|фотография", "VISUALIZER": "визуализатор|спектр",
}
NEVER = {"CAMERA"}                   # камера только по прямому слову хозяина на самой панели
BUTTONS = {"next": "следующий|дальше|следующая", "prev": "предыдущий|назад|предыдущая|прошлый"}
LAT = dict(zip("абвгдежзийклмнопрстуфхцчшщъыьэюя",
               "a b v g d e zh z i y k l m n o p r s t u f h ts ch sh sch - y - e yu ya".replace("-", "").split(" ")))


def words(t):
    return re.findall(r"[a-zа-я0-9]+", t.lower().replace("ё", "е"))


def same(a, b):
    """Одно слово в разных падежах: «биржа» и «биржу», но не «океан» и «океанариум»."""
    if a == b:
        return True
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    return abs(len(a) - len(b)) <= 2 and n >= max(3, min(len(a), len(b)) - (1 if min(len(a), len(b)) < 7 else 2))


def find(text, options):
    """(«экран», имя страницы, как назвать вслух), («кнопка», next|prev, …) или None."""
    w = words(text)
    verb = bool(w) and w[0] in VERBS
    screen = any(x in SCREEN for x in w)
    if not (verb or screen) or (not verb and w[0] not in SCREEN | set(words(" ".join(BUTTONS.values())))):
        return None
    rest = [x for x in w[1 if verb else 0:] if x not in SCREEN and x not in FILL]
    if not rest:
        return None
    for button, names in BUTTONS.items():
        if screen and len(rest) == 1 and any(same(rest[0], n) for n in names.split("|")):
            return "button", button, names.split("|")[0]
    exact, close = [], []
    for page, names in NAMES.items():
        if page not in options or page in NEVER or (page in ONLY_SCREEN and not screen):
            continue
        for name in names.split("|"):
            n = [x for x in words(name) if x not in FILL]
            if n == rest:
                exact.append((page, name))
            elif len(n) == len(rest) and all(same(x, y) for x, y in zip(rest, n)):
                close.append((page, name))
    for hits in (exact, close):
        if len({p for p, _ in hits}) == 1:
            return "screen", hits[0][0], hits[0][1]
        if hits:
            return None
    # Экраны, которых нет в списке: их рисует Оракул, а называет латиницей.
    said = "".join(LAT.get(c, c) for c in " ".join(rest))
    best = [(difflib.SequenceMatcher(None, said, o.lower()).ratio(), o) for o in options if o not in NEVER and (screen or o not in ONLY_SCREEN)]
    top = max(best, default=(0, ""))
    return ("screen", top[1], " ".join(rest)) if top[0] >= 0.85 else None


M = "matrix_monitor_"
CHOOSE = "select." + M + "choose"          # список экранов держит монитор панели
TURN = {"сделай", "сделать", "убавь", "убавить", "прибавь", "прибавить", "добавь", "добавить", "уменьши", "уменьшить", "увеличь", "увеличить", "установи", "установить",
        "выключи", "выключить", "отключи", "отключить", "останови", "остановить", "стоп"}
SMALL = {"процент", "процента", "процентов", "до", "по", "чуть", "немного", "еще", "ее", "его", "светодиодную", "и"}
LEVEL = {"максимум": 100, "максимальная": 100, "максимальную": 100, "полную": 100, "минимум": 5, "минимальная": 5, "минимальную": 5, "половина": 50, "половину": 50, "среднюю": 50}
BRIGHT = {"ярче": 20, "поярче": 20, "темнее": -20, "потемнее": -20, "тусклее": -20}
LOUD = {"громче": 15, "погромче": 15, "тише": -15, "потише": -15}
MORE, LESS = {"прибавь", "прибавить", "добавь", "добавить", "увеличь", "увеличить"}, {"убавь", "убавить", "уменьши", "уменьшить"}
OFF = {"выключи", "выключить", "отключи", "отключить", "останови", "остановить", "стоп"}


def control(text):
    """Яркость, громкость, карусель, состояние. Только если вся фраза об этом: «нарисуй закат поярче» сюда не попадёт."""
    w = words(text)
    s = set(w)
    left = [x for x in w if x not in VERBS | TURN | SCREEN | FILL | SMALL and x not in LEVEL and not x.isdigit()]
    num = next((min(100, int(x)) for x in w if x.isdigit()), None)
    if num is None:
        num = next((LEVEL[x] for x in w if x in LEVEL), None)
    for key, noun, steps, low in (("brightness", "ярк", BRIGHT, 1), ("volume", "громк|звук", LOUD, 0)):
        if len(left) != 1 or not (left[0] in steps or any(left[0].startswith(n) for n in noun.split("|"))):
            continue
        if left[0] in steps:
            return "step", key, steps[left[0]]
        if num is not None:
            return "set", key, max(low, num)
        if key == "volume" and s & OFF:
            return "press", "quiet", "Тишина."
        if s & MORE:
            return "step", key, 20
        if s & LESS:
            return "step", key, -20
    if left == ["тишина"]:
        return "press", "quiet", "Тишина."
    if len(left) == 1 and left[0].startswith("карусел"):
        return "switch", "carousel", not s & OFF
    if re.fullmatch(r"(проверь|проверить|как( там| дела)?( у)?|состояние|что с|все ли в порядке с) (панел\w+|экран\w*)", " ".join(w)):
        return "status", None, None
    return None


async def act(hass, text):
    """Сделать сразу, без Claude, и сказать, что вышло. None: это просьба к Оракулу."""
    now = hass.states.get(CHOOSE)
    todo = control(text) or (find(text, now.attributes.get("options") or []) if now else None)
    if not todo:
        return None
    if not now or now.state == "unavailable":
        return "Панель не отвечает."
    kind, what, more = todo

    async def call(domain, service, key, **data):
        await hass.services.async_call(domain, service, {"entity_id": "%s.%s%s" % (domain, M, key), **data}, blocking=True)

    def state(e):
        s = hass.states.get(e)
        return s.state if s else ""

    if kind == "status":
        if state("binary_sensor." + M + "online") == "off":
            return "Панель не отвечает."
        if state("binary_sensor." + M + "problem") == "on":
            return "На панели неисправность: %s." % state("sensor." + M + "status")
        return "С панелью всё в порядке."
    if kind in ("step", "set"):
        try:
            was = round(float(state("number." + M + what)))
        except ValueError:
            return "Панель не отвечает."
        new = more if kind == "set" else max(1 if what == "brightness" else 0, min(100, was + more))
        await call("number", "set_value", what, value=new)
        return "%s %d из ста." % ("Яркость" if what == "brightness" else "Громкость", new)
    if kind == "press":
        await call("button", "press", what)
        return more
    if kind == "switch":
        await call("switch", "turn_on" if more else "turn_off", what)
        return "Карусель включена." if more else "Карусель остановлена."
    if kind == "button":
        await call("button", "press", what)
        return "Готово."
    await call("select", "select_option", "choose", option=what)
    for _ in range(12):
        if state(CHOOSE) == what:
            return "Включила: %s." % more
        await asyncio.sleep(0.2)
    return "Команду отправила, но панель пока не переключилась."
