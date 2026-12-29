"""Оракул: свободная речь от Алисы -> агент панели -> ответ голосом. Без импорта Home Assistant, чтобы проверять отдельно."""
import asyncio
import re
import time

SESSION = 77            # разговор на панели: «да» после вопроса агента попадает туда же
FAST_S = 2.4            # Алиса ждёт навык около четырёх секунд
LONG_S = 900            # мелодия или экран могут делаться минутами
SPOKEN = 600            # дольше слушать никто не станет, остальное на экране

WHY = {403: "Панель не приняла пин-код.", 409: "На панели ещё не задан пин-код.", 429: "Панель закрыла вход на минуту: пин-код был неверным.",
       503: "Агент занят, повторите чуть позже.", 400: "Вопрос слишком длинный."}


# «Попроси Оракула поставить таймер»: до навыка доходит «поставить», а панель сама понимает «поставь».
SAY = {"поставить": "поставь", "установить": "поставь", "завести": "заведи", "убрать": "убери", "отменить": "отмени", "удалить": "удали",
       "напомнить": "напомни", "разбудить": "разбуди", "сделать": "сделай", "показать": "покажи", "включить": "включи", "выключить": "выключи",
       "написать": "напиши", "сочинить": "сочини", "нарисовать": "нарисуй", "сыграть": "сыграй", "рассказать": "расскажи", "найти": "найди",
       "создать": "создай", "запомнить": "запомни", "открыть": "открой", "сказать": "скажи"}


def order(text):
    """Просьба как прямое указание."""
    first, _, rest = text.strip().partition(" ")
    return (SAY.get(first.lower(), first) + " " + rest).strip()


class PanelError(Exception):
    """Понятная человеку причина, её и произнесёт колонка."""


def ticket(text):
    """Колонка сама открыла разговор: вместо речи приходит служебный номер. Оракулу его отдавать нельзя, это платный вопрос ни о чём."""
    return bool(re.fullmatch(r"(?:скажи навыку\b.*?)?[\d\s]{6,}", (text or "").strip().lower()))


HALF = {"включи", "включить", "покажи", "показать", "открой", "открыть", "сделай", "сделать", "поставь", "поставить", "нарисуй", "нарисовать", "включи экран", "включить экран"}
BYE = {"спасибо", "все спасибо", "нет спасибо", "спасибо все", "ничего не надо", "не надо", "не нужно", "достаточно", "пока"}
CALL = re.compile(r"^(?:алиса\s+)?(?:(?:попроси|спроси|скажи|узнай|передай|запусти навык)\s+)?(?:у\s+)?(?:оракул[ауе]?|агент[ау]?)(?:\s+панели)?(?:\s+|$)", re.I)


def plain(text):
    """Разговор ещё открыт, а хозяин снова зовёт по имени: «спроси Оракула, какая погода». Остаётся сама просьба, может быть пустая."""
    return CALL.sub("", re.sub(r"[\s,]+", " ", text or "").strip(), count=1).strip()


def speech(text):
    """Ответ агента для голоса: без разметки, ссылок и значков, не длиннее SPOKEN."""
    t = (text or "").strip()
    if t in ("", "."):
        return "Готово, смотрите на панель."
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"https?://\S+", "", t)
    t = re.sub(r"[*`]+", "", t)
    t = re.sub(r"[_#>|]+", " ", t)
    t = re.sub(r"(?m)^\s*[-•]\s+", "", t)
    t = re.sub(r"[\u2190-\u2bff\ufe0f\U0001f000-\U0001faff]", " ", t)
    t = re.sub(r"\s*\n+\s*", ". ", t)
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"([.!?…:;,])\s*\.(?=\s|$)", r"\1", t).strip()
    if len(t) <= SPOKEN:
        return t or "Готово, смотрите на панель."
    cut = t[:SPOKEN]
    end = max(cut.rfind(c) for c in ".!?…")
    cut = cut[:end + 1] if end > SPOKEN // 3 else cut.rsplit(" ", 1)[0] + "."
    return cut + " Остальное на экране."


def asks(text):
    """Агент ждёт ответа: микрофон надо открыть снова."""
    return (text or "").rstrip().endswith("?")


class Oracle:
    def __init__(self, post, speak, log=lambda *_: None, sleep=asyncio.sleep, at_once=None):
        self.post, self.speak, self.log, self.sleep = post, speak, log, sleep
        self.at_once = at_once
        self.jobs = set()
        self.half = None         # начатая просьба: «включи» без названия
        self.opening = None      # чем начать разговор, который колонка открывает по нашей просьбе

    async def _call(self, body, tries=1):
        for n in range(tries):
            try:
                code, d = await self.post(body)
            except Exception as e:  # noqa: BLE001  сеть: причина не важна, панель не ответила
                self.log("panel: %s" % type(e).__name__)
                if n + 1 < tries:
                    await self.sleep(1)
                    continue
                raise PanelError("Панель не отвечает.") from None
            if code == 200 and d.get("success"):
                return d
            raise PanelError(WHY.get(code, "Панель отказала."))

    async def answer(self, question):
        # Задание посылается один раз: повтор мог бы стоить второго вопроса.
        qid = (await self._call({"ask": order(question), "screen": True, "session": SESSION, "aloud": False}))["id"]
        until, wait = time.monotonic() + LONG_S, 0.25
        while time.monotonic() < until:
            await self.sleep(wait)
            wait = min(wait * 1.5, 2)
            s = await self._call({"state": qid}, tries=8)
            if s.get("done"):
                return s.get("text") or ""
        raise PanelError("Агент так и не ответил.")

    async def heard(self, question, station):
        """Что сказать сразу: (текст, держать ли микрофон). Долгий ответ придёт на колонку сам."""
        say, more = await self._heard(question, station)
        self.log("said: %s%s" % (say, " [микрофон]" if more else ""))
        return say, more

    async def _heard(self, question, station):
        if ticket(question):
            say, self.opening = self.opening or "Слушаю.", None
            return say, True
        self.log("heard: %s" % question)       # что расслышала Алиса: только в журнале самого Home Assistant
        question = plain(question)
        if not question:
            return "Слушаю.", True
        if question.lower() in HALF:
            self.half = question
            return "Что именно?", True
        half, self.half = self.half, None
        if half and question.split()[0].lower() not in HALF and question.lower() not in BYE:
            question = half + " " + question      # «включи» … «аквариум»
        if question.lower() in BYE:
            return "Пожалуйста.", False
        if self.at_once:
            try:
                said = await self.at_once(question)
            except Exception as e:  # noqa: BLE001  Home Assistant отказал: Оракулу такую просьбу не передаём, она стала бы платной
                self.log("screen: %s" % type(e).__name__)
                return "Не получилось переключить экран.", False
            if said:
                return said, False
        job = asyncio.ensure_future(self.answer(question))
        done, _ = await asyncio.wait({job}, timeout=FAST_S)
        if done:
            try:
                text = job.result()
            except PanelError as e:
                return str(e), False
            return speech(text), asks(text)
        late = asyncio.ensure_future(self._late(job, station))
        self.jobs.add(late)
        late.add_done_callback(self.jobs.discard)
        return "Принято, агент думает.", False

    async def _late(self, job, station):
        try:
            text = await job
            say, more = speech(text), asks(text)
        except PanelError as e:
            say, more = str(e), False
        self.opening = say if more else None
        self.log("late: %s%s" % (say, " [микрофон]" if more else ""))
        await self.speak(say, station, more)

    def stop(self):
        for j in list(self.jobs):
            j.cancel()
