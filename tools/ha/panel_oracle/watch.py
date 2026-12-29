"""Дела панели вслух: напоминание, таймер, будильник или источник сработали, и Алиса говорит об этом.

Мост читает список дел: с прошивкой 2.36 каждые десять секунд, в нём счётчик выполненного ("ran"), со старой каждые полминуты и
точно к сроку. Сработало ли дело, решает только панель: в её истории появляется строка. Поэтому отложенное панелью с ночи на утро прозвучит утром, а не дважды. Без импорта Home Assistant."""
import asyncio
import time

EVERY, OFTEN = 30, 10
QUIET = (23, 8)              # обычные сообщения источников ночью молчат; будильник и таймер поставил хозяин


def phrase(name, note, steps):
    """Что сказать о строке истории. None: вслух не нужно (яркость, свет, копия, экран)."""
    acts = {s.get("do"): (s.get("text") or "").strip() for s in steps}
    note = (note or "").strip()
    end = lambda t: t if t[-1:] in ".!?…" else t + "."
    if not acts:                                           # разовое дело промелькнуло между двумя взглядами
        acts = {"timer": ""} if note.startswith("таймер") else {"alarm": ""} if note.startswith("будильник") else {}
    if "alarm" in acts:
        return "Будильник. " + end(acts["alarm"] or name)
    if "timer" in acts:
        t = acts["timer"]
        return "Время вышло." + (" " + end(t) if t and "таймер" not in t.lower() else "")
    if "say" in acts:
        return "Напоминание. " + end(acts["say"] or name)
    if "ask" in acts:
        return end("Агент ответил по делу «%s», ответ на панели" % name) if note.startswith("ответ получен") else None
    if "api" in acts:
        return None if not note or note.startswith(("спрошено у", "источник")) else end(note)
    if "health" in acts:
        return None if "панель в порядке" in note else end("Проверка панели: " + note)
    return None


class Watch:
    def __init__(self, post, speak, log=lambda *_: None, clock=time.time, sleep=asyncio.sleep):
        self.post, self.speak, self.log, self.clock, self.sleep = post, speak, log, clock, sleep
        self.tasks = None        # номер -> дело, как было в прошлый раз
        self.steps = {}          # имя -> шаги: разовое дело после срока из списка исчезает
        self.seen = set()
        self.ran = None          # счётчик панели
        self.after = 0           # досматривать историю до этого времени: ответ источника приходит позже

    async def _get(self, op):
        code, d = await self.post({"op": op})
        if code in (403, 409, 429):
            raise PermissionError(code)
        if code != 200 or not d.get("success"):
            raise OSError(code)
        return d

    async def _story(self):
        return [(e.get("t", 0), e.get("n", ""), e.get("x", "")) for e in (await self._get("story")).get("story", [])]

    async def look(self):
        now = self.clock()
        got = await self._get("list")
        tasks, count = {t["id"]: t for t in got.get("tasks", [])}, got.get("ran")
        for t in tasks.values():
            self.steps[t["name"]] = t.get("steps", [])
        if self.tasks is None:                         # начали: прошлое не пересказываем
            self.seen = set(await self._story())
            self.tasks, self.ran = tasks, count
            return
        ran = count != self.ran
        self.ran = count
        for i, old in self.tasks.items():
            new = tasks.get(i)
            if new is None:
                ran = True                                 # сработало или удалено, скажет история: часы у нас и у панели свои
            elif new.get("runs") != old.get("runs") or new.get("last") != old.get("last"):
                ran = True
            if ran and any(s.get("do") in ("api", "ask") for s in old.get("steps", [])):
                self.after = now + 300
        self.tasks = tasks
        if ran:
            self.after = max(self.after, now + 45)         # история могла не ответить или ещё не записаться: спросим снова
        if now < self.after:
            for e in sorted(set(await self._story()) - self.seen):
                self.seen.add(e)
                await self.tell(e)

    async def tell(self, e):
        _, name, note = e
        steps = self.steps.get(name, [])
        text = phrase(name, note, steps)
        if not text:
            return
        hour = time.localtime(self.clock()).tm_hour
        if (hour >= QUIET[0] or hour < QUIET[1]) and not (any(s.get("do") in ("alarm", "timer") for s in steps) or note.startswith(("таймер", "будильник"))):
            self.log("task, quiet at night: %s" % text)
            return
        self.log("task: %s" % text)
        await self.speak(text)

    def pause(self):
        now = self.clock()
        due = [t["next"] for t in (self.tasks or {}).values() if t.get("on") and (t.get("next") or 0) > now]
        if now < self.after:
            return 5
        if any(t.get("on") and now - 90 < (t.get("next") or 0) <= now for t in (self.tasks or {}).values()):
            return 2                                       # срок прошёл, панель вот-вот сделает
        return max(1, min([EVERY if self.ran is None else OFTEN] + [x - now + 1.5 for x in due]))

    async def run(self):
        while True:
            try:
                await self.look()
                wait = self.pause()
            except PermissionError:
                self.log("tasks: the panel refused the PIN, not asking again")
                return                                  # повторы заперли бы вход и хозяину
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001  панель перезапускается или сеть пропала: спросим позже
                self.log("tasks: %s" % type(e).__name__) if not isinstance(e, (OSError, asyncio.TimeoutError)) else None
                self.after = self.clock() + 45              # что сработало, пока панель молчала, прочтём в истории
                wait = 5 if self.tasks is not None else EVERY
            await self.sleep(wait)
