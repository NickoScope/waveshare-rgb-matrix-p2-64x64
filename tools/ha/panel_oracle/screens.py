"""«Включи экран аквариум»: узнать экран по словам сразу, без вопроса к Claude. Не узнали: просьба идёт Оракулу."""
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
