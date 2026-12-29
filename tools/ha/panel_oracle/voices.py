"""Колонки: какие есть, какие хозяин выбрал на странице панели, и речь на одной или сразу на нескольких.

Выбор хранит панель (страница «Звук», /api/speakers). Мост раз в несколько секунд отдаёт ей список колонок и забирает, что сказать:
код подключения или слова агента. Старая прошивка этого адреса не знает: тогда говорит колонка из настройки. Без Home Assistant."""
import asyncio

EVERY, OLD = 5, 600


def digits(code):
    """«4729» вслух: по одной цифре, чтобы успеть записать."""
    return ", ".join(str(code))


class Voices:
    def __init__(self, post, listing, say, fallback, voice=None, log=lambda *_: None, sleep=asyncio.sleep):
        # listing() -> [{"id", "name", "kind", "on"}], kind alice или ma; say(text, id, mic) говорит в одном месте
        self.post, self.listing, self.say, self.fallback, self.log, self.sleep = post, listing, say, fallback, log, sleep
        self.voice = voice              # голос, который мост одалживает динамику панели
        self.me = None                  # как панель зовут в Music Assistant: среди плееров её не показываем
        self.chosen = None              # None: панель о колонках не знает

    def places(self):
        return [x for x in self.listing() if x["on"] and not (x["kind"] == "ma" and x["name"] == self.me)]

    def targets(self, only=None):
        live = [x["id"] for x in self.places()]
        want = only or self.chosen
        if want is None:
            return [self.fallback] if self.fallback in live else live[:1]
        return [x for x in want if x in live]

    async def aloud(self, text, only=None, mic=False):
        """Сразу во всех выбранных местах. Микрофон открывает одна Алиса, иначе ответ услышали бы несколько."""
        to = self.targets(only)
        if not to:
            if self.chosen != []:                      # пусто по выбору хозяина: говорит только панель или никто
                self.log("aloud: no chosen speaker is online")
            return False
        alice = {x["id"] for x in self.places() if x["kind"] == "alice"}
        asks = next((x for x in to if x in alice), None) if mic else None
        done = await asyncio.gather(*(self.say(text, x, x == asks) for x in to), return_exceptions=True)
        bad = [x for x, r in zip(to, done) if isinstance(r, Exception)]
        if bad:
            self.log("aloud: %d of %d speakers failed" % (len(bad), len(to)))
        return len(bad) < len(to)

    async def sync(self):
        code, d = await self.post({"op": "sync", "list": self.places(), "voice": self.voice})
        if code == 404:
            self.chosen = None
            return OLD
        if code in (403, 409, 429):
            raise PermissionError(code)
        if code != 200 or not d.get("success"):
            raise OSError(code)
        self.chosen, self.me = d.get("chosen", []), d.get("self")
        if not self.chosen:
            # Хозяин ещё ничего не подключал: говорит колонка из настройки, иначе напоминания пропали бы молча.
            _, all_ = await self.post({"op": "list"})
            if not any(x.get("on") or (x.get("joined") and x.get("id") != "panel") for x in all_.get("speakers", [])):
                self.chosen = None
        pair = d.get("pair")
        if pair:
            await self.say("Код подключения: %s. Повторяю: %s." % (digits(pair["code"]), digits(pair["code"])), pair["id"], False)
        for x in d.get("say", []):
            self.log("agent: %s" % x["text"])
            await self.aloud(x["text"], x.get("to") or None, bool(x.get("ask")))
        return EVERY

    async def run(self):
        while True:
            try:
                wait = await self.sync()
            except PermissionError:
                self.log("speakers: the panel refused the PIN, not asking again")
                return
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001  панель перезапускается или колонка отказала
                if not isinstance(e, (OSError, asyncio.TimeoutError)):
                    self.log("speakers: %s" % type(e).__name__)
                wait = 30
            await self.sleep(wait)
