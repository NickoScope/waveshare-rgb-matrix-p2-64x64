"""Надзор за LED-панелью NickoScope-Matrix из Home Assistant.

Раз в N минут (N меняется на дашборде, от 1 до 60) обходит панель по домашней сети, только читая: связь, перезапуски,
память, Wi-Fi, модуль Sense, ночные часы, экран, карта, звук, инструменты, агент, биржа, медиаплеер, поезда, рейсы, яхты,
MQTT, климат, пульт. Тяжёлое (экраны Lua, смены экранов, страницы в браузере) не чаще раза в 10 минут. Неисправность
объявляется, когда плохо два обхода подряд; ушла: объявляется и это. Молчание самой панели тоже ждёт второго раза.

В Home Assistant появляется устройство «Монитор панели» (MQTT discovery): состояние, число неисправностей, таблица проверок
и последние события в атрибутах, память, сигнал, время работы, прошивка; ручки: частота, вкл/выкл, уведомления, «проверить
сейчас». Уведомления идут в notify.<notify> из apps.yaml, а без него в колокольчик Home Assistant.

И пульт: какой экран открыт (взгляд раз в 10 с), выбор экрана, яркость, громкость, карусель, повороты и нажатие ручки. Для них
второй поток: нажатие не должно ждать, пока кончится обход. Карточка дашборда: tools/ha/matrix-panel-card.js.

Свой поток: обход длится до 20 с, а обратные вызовы AppDaemon ждать не должны. Логин брокера из secrets.yaml, в журнал он не
попадает. Без AppDaemon файл можно запустить на любом компьютере: python3 matrix_monitor.py 192.168.4.107 (один обход).
"""
import json
import os
import queue
import threading
import time
import urllib.parse
import urllib.request

WHY = {0: "причина неизвестна", 1: "включили питание", 2: "внешний сброс", 3: "обновление или команда", 4: "КРАХ программы", 5: "вочдог прерываний",
       6: "ЗАВИСАНИЕ, вочдог задач", 7: "другой вочдог", 8: "сон", 9: "ПРОСАДКА ПИТАНИЯ", 10: "SDIO"}
PART = {0: "нет", 1: "работает", 2: "НЕИСПРАВНО"}
PAGES = ("/", "/agent", "/sound", "/sd", "/tasks", "/links", "/transit", "/home", "/sense")
HEAVY_S = 600
EVENTS = 40
GLANCE_S = 10
PUSH = {"prev": "ccw", "next": "cw", "press": "ok", "home": "home"}


class Panel:
    """Знает только, как спросить панель и что считать исправным. Без Home Assistant."""

    def __init__(self, host, tell, old=None, pause=0.4):
        self.host, self.tell, self.pause = host, tell, pause
        s = old or {}
        self.last = s.get("last")              # прошлый /api/info, нужное из него
        self.seen = s.get("seen", {})          # проверка -> {bad, told, since, words}
        self.num = s.get("num", {})            # счётчики и наибольшие числа
        self.silent = s.get("silent", 0)
        self.silent_since = s.get("silent_since", 0)
        self.parts = s.get("parts", {})
        self.heavy_at = 0
        self.info = {}

    def state(self):
        return {"last": self.last, "seen": self.seen, "num": self.num, "silent": self.silent, "silent_since": self.silent_since, "parts": self.parts}

    def raw(self, path, timeout=12):
        with urllib.request.urlopen("http://%s%s" % (self.host, path), timeout=timeout) as r:
            return r.read()

    def post(self, path, body):
        q = urllib.request.Request("http://%s%s" % (self.host, path), json.dumps(body).encode(), {"Content-Type": "application/json"})
        with urllib.request.urlopen(q, timeout=8) as a:
            return a.read()

    def glance(self, whole):
        """Что на экране сейчас; whole: ещё яркость и звук."""
        d = self.js("/api/panel")
        now = d["now"]
        names = []
        for x in d["pages"]:
            if x["name"] and x["name"] not in names:
                names.append(x["name"])
        o = {"page": now.get("name") or "без имени", "style": now.get("styleName"), "off": bool(now.get("off")), "carousel": bool(d["carousel"]["enabled"]), "pages": names}
        self.where = {x["name"]: x["i"] for x in reversed(d["pages"])}
        if whole:
            o["brightness"] = self.js("/api/status").get("brightness")
            s = self.js("/api/sound")["state"]
            o["volume"], o["playing"] = s.get("volume"), (s.get("title") or s.get("name") or "") if s.get("kind") else ""
            n = self.js("/api/night")
            o["night"] = bool(n["now"])
        return o

    def js(self, path):
        return json.loads("".join(c for c in self.raw(path).decode(errors="replace") if ord(c) > 31))

    # ---- один обход
    def round(self):
        t = time.time()
        try:
            d = self.js("/api/info")
            ms = round((time.time() - t) * 1000)
        except Exception as e:                 # что бы ни случилось: панель не ответила
            if not self.silent:
                self.silent_since = t
            self.silent += 1
            if self.silent == 2:
                self.tell("панель НЕ ОТВЕЧАЕТ (%s)" % type(e).__name__, True)
            return False
        if self.silent >= 2:
            self.tell("панель снова отвечает, молчала %d мин" % max(1, round((t - self.silent_since) / 60)), False)
        self.silent = 0
        self.info = {"version": d.get("version"), "uptime_h": round(d.get("uptime", 0) / 3600, 1), "rssi": d.get("rssi"), "memory": d.get("dmaFree"),
                     "memory_min": d.get("dmaMin"), "ms": ms, "fails": d.get("allocFails", 0), "sense": (d.get("link") or {}).get("fw")}
        self.compare(d, t)
        whole = t - self.heavy_at >= HEAVY_S
        self.checks(d, whole)
        if whole:
            self.heavy_at = t
        return True

    def compare(self, d, t):
        """Что случилось с прошлого раза."""
        a = self.last
        link = d.get("link") or {}
        wifi = d.get("wifi") or {}
        now = {"at": t, "version": d.get("version"), "uptime": d.get("uptime", 0), "fails": d.get("allocFails", 0) or 0, "fw": link.get("fw"), "sense_up": link.get("up"),
               "sense_s": link.get("xiaoUpS"), "drops": wifi.get("drops", 0) or 0}
        self.last = now
        if not a:
            return
        if now["version"] != a["version"]:
            self.tell("прошивка %s → %s" % (a["version"], now["version"]), False)
        if now["uptime"] < a["uptime"]:
            why = d.get("resetReason")
            hours = max(0, (a["uptime"] + (t - a["at"]) - now["uptime"]) / 3600)
            self.tell("панель перезапустилась: %s; до этого работала %.1f ч" % (WHY.get(why, why), hours), why not in (1, 3))
            crash = d.get("lastCrash") or {}
            if crash.get("thisBoot"):
                self.tell("крах: задача %s, %s" % (crash.get("task"), crash.get("causeName")), True)
            a = dict(a, fails=0, drops=0)
        if now["fails"] > a["fails"]:
            self.tell("не хватило памяти: +%d (задача %s, %s Б)" % (now["fails"] - a["fails"], d.get("allocFailTask"), d.get("allocFailBytes")), False)
        if now["drops"] > a["drops"]:
            self.tell("обрывы Wi-Fi: +%d" % (now["drops"] - a["drops"]), False)
        if a.get("fw") and now["fw"] and now["fw"] != a["fw"]:
            self.tell("модуль Sense %s → %s" % (a["fw"], now["fw"]), False)
        elif None not in (a.get("sense_s"), now["sense_s"]) and now["sense_s"] + 5 < a["sense_s"]:
            self.tell("модуль Sense перезапустился, работал %.1f ч" % (a["sense_s"] / 3600), False)

    def checks(self, d, whole):
        num, out = self.num, []

        def check(name, f):
            try:
                good, words = f()
            except Exception as e:
                good, words = False, "не отвечает (%s)" % type(e).__name__
            out.append((name, bool(good), str(words)))
            if self.pause:
                time.sleep(self.pause)

        def least(key, n):                     # не должно стать меньше, чем бывало на этой прошивке
            k = key + "@" + str(d.get("version"))
            for x in [x for x in num if x.startswith(key + "@") and x != k]:
                del num[x]
            most = num[k] = max(n, num.get(k, 0))
            return n >= most, str(n) + ("" if n >= most else ", было %d" % most)

        def grows(key, n, most):               # не должно расти быстрее
            was = num.get(key, n)
            num[key] = n
            return n - was <= most, "новых %d" % max(0, n - was)

        def sense():
            link = d.get("link") or {}
            if not link.get("up"):
                return False, "нет связи по проводу"
            parts = {p["name"]: p["state"] for p in self.js("/api/sense").get("parts", [])}
            bad = [k for k, v in parts.items() if v == 2]
            for k, v in parts.items():
                if k in self.parts and self.parts[k] != v:
                    self.tell("часть Sense «%s»: %s → %s" % (k, PART.get(self.parts[k], "?"), PART.get(v, "?")), v == 2)
            self.parts = parts
            return not bad, "работает, частей %d" % len(parts) if not bad else "неисправно: " + ", ".join(bad)

        def night():
            n = self.js("/api/night")
            m = time.localtime()
            m = m.tm_hour * 60 + m.tm_min
            a, b = (int(x[:2]) * 60 + int(x[3:]) for x in (n["from"], n["to"]))
            if not n["on"]:
                return True, "выключены хозяином"
            if not (a <= m < b if a < b else m >= a or m < b):
                self.no_night = None
                return True, "сейчас день, включатся в " + n["from"]
            if n["now"]:
                self.no_night = None
                return True, "на экране до " + n["to"]
            idle = ((self.js("/api/knob").get("stats") or {}).get("agoMs") or 0) / 60000
            page = (self.js("/api/panel").get("now") or {}).get("name")
            if idle < 6:
                self.no_night = None
                return True, "панелью пользуются"
            # Будильник держит свою страницу поверх ночных часов 10 минут: это не поломка.
            self.no_night = getattr(self, "no_night", None) or time.time()
            gone = (time.time() - self.no_night) / 60
            if gone < 13:
                return True, "уступили будильнику или сообщению, %d мин" % gone
            return False, "НЕТ на экране %d мин, там %s, ручку не трогали %d мин" % (gone, page, idle)

        def screen():
            s = self.js("/api/status")
            return (s["displayOn"] or s["scheduledOff"] or s["forcedOff"],
                    "горит" if s["displayOn"] else "выключен по расписанию" if s["scheduledOff"] else "выключен рукой" if s["forcedOff"] else "ПОГАС")

        def card():
            c = self.js("/api/clips")["card"]
            return (c["mounted"] and c["freeKB"] > 500000, "свободно %.1f ГБ" % (c["freeKB"] / 1048576) if c["mounted"] else "не подключена")

        snd = {}

        def sound():
            snd.update(self.js("/api/sound")["state"])
            return not snd["codecMissing"], "громкость %s" % snd.get("volume") if not snd["codecMissing"] else "микросхема не отвечает"

        def assistant():
            m = snd.get("ma") or {}
            return m.get("up") or not m.get("on"), "на связи" if m.get("up") else "выключен" if not m.get("on") else "нет связи"

        def agent():
            a = self.js("/api/agent")
            bad = [x for x, k in (("нет ключа", "key"), ("нет PIN", "pin"), ("не загружен", "loaded")) if not a.get(k)]
            return not bad, ", ".join(bad) or "готов, вопросов сегодня %s из %s, $%.2f" % (a["asks"], a["asksMax"], a["usd"])

        def bridge(path):
            b = self.js(path)["bridge"]
            return b == "online", "мост на связи" if b == "online" else "мост: %s" % b

        def fails(path):
            x = self.js(path)["direct"]
            good, words = grows(path, x["fails"], 3)
            return good and x["built"], "отказов: " + words

        house = {}

        def bus():
            house.update(self.js("/api/home"))
            b = house["bus"]
            return b["up"] or not b["set"], "на связи" if b["up"] else "нет связи"

        def climate():
            c = house.get("climate") or {}
            return c.get("there"), "%s °C, %s %%" % (c.get("t"), c.get("rh")) if c.get("there") else "датчик не отвечает"

        def remote():
            r = self.js("/api/ir")
            return r["receiver"] == "listening" or not r["enabled"], "слушает" if r["receiver"] == "listening" else r["receiver"]

        def sites():
            bad = []
            for u in PAGES:
                try:
                    if len(self.raw(u)) < 500:
                        bad.append(u)
                except Exception:
                    bad.append(u)
                if self.pause:
                    time.sleep(self.pause)
            return not bad, "все %d открываются" % len(PAGES) if not bad else "не открываются: " + " ".join(bad)

        def clock():
            x = round(self.js("/api/worldclock")["utc"] - time.time())
            return abs(x) < 6, "точное" if abs(x) < 6 else "расхождение %d с" % x

        check("Память", lambda: ((d.get("dmaFree") or 0) > 3000, "свободно %.1f КБ" % ((d.get("dmaFree") or 0) / 1024)))
        check("Wi-Fi", lambda: ((d.get("rssi") or -99) > -78, "%s дБм" % d.get("rssi")))
        check("Модуль Sense", sense)
        check("Ночные часы", night)
        check("Точное время", clock)
        check("Экран", screen)
        check("Страницы панели", lambda: least("pages", len(self.js("/api/panel")["pages"])))
        check("SD-карта", card)
        check("Звук", sound)
        check("Живые инструменты", lambda: (snd.get("recorded"), "в памяти" if snd.get("recorded") else "нет, тембры считаются"))
        check("Разрывы звука", lambda: grows("gaps", snd.get("gaps") or 0, 20))
        check("Music Assistant", assistant)
        check("Агент", agent)
        check("Биржа", lambda: bridge("/api/market"))
        check("Медиаплеер", lambda: bridge("/api/media"))
        check("Поезда", lambda: fails("/api/railboard"))
        check("Рейсы", lambda: fails("/api/flightboard"))
        check("Яхты", lambda: (lambda y: (y["keyPresent"], "ключ на месте" if y["keyPresent"] else "нет ключа"))(self.js("/api/yachtradar")))
        check("MQTT", bus)
        check("Климат", climate)
        check("ИК-пульт", remote)
        if whole:
            check("Экраны Lua", lambda: least("lua", len(self.js("/api/lua")["effects"])))
            check("Смены экранов", lambda: least("transit", len(self.js("/api/transit")["list"])))
            check("Страницы в браузере", sites)

        t = int(time.time())
        for name, good, words in out:
            c = self.seen.setdefault(name, {"bad": 0, "told": False, "since": t})
            if good:
                if c["told"]:
                    c["since"] = t
                    self.tell("%s: снова в порядке (%s)" % (name, words), False)
                c["bad"], c["told"] = 0, False
            else:
                c["bad"] += 1
                if c["bad"] == 1:
                    c["first"] = t
                if c["bad"] >= 2 and not c["told"]:
                    c["told"], c["since"] = True, c.get("first", t)
                    self.tell("%s: %s" % (name, words), True)
            c["words"] = words

    def table(self):
        return [{"name": n, "ok": not c["told"], "wait": bool(c["bad"]) and not c["told"], "text": c.get("words", ""), "since": c["since"]} for n, c in self.seen.items()]

    def troubles(self):
        return (["Панель не отвечает"] if self.silent >= 2 else []) + [n for n, c in self.seen.items() if c["told"]]


try:
    import appdaemon.plugins.hass.hassapi as hass
    import paho.mqtt.client as mqtt
except ImportError:                            # на обычном компьютере: только класс Panel и запуск из командной строки
    hass = None

if hass:
    class MatrixMonitor(hass.Hass):
        def initialize(self):
            a = self.args
            if not a.get("mqtt_host") or not a.get("panel"):
                raise ValueError("matrix_monitor: нужны panel и mqtt_host, адресами")
            self.base = str(a.get("topic_base", "nickoscope_matrix_monitor"))
            self.file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "matrix_monitor_state.json")
            try:
                with open(self.file, encoding="utf-8") as f:
                    s = json.load(f)
            except (OSError, ValueError):
                s = {}
            self.events = s.get("events", [])
            self.set = dict({"interval": 2, "on": True, "notify": True}, **s.get("set", {}))
            self.checked = s.get("checked")
            self.panel = Panel(str(a["panel"]), self.happened, s.get("panel"))
            self.bell = str(a.get("notify", "")).strip()
            self.stop, self.wake, self.once = threading.Event(), threading.Event(), False
            c = self.bus = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="matrix-monitor-ha")
            if a.get("mqtt_user"):
                c.username_pw_set(str(a["mqtt_user"]), str(a.get("mqtt_pass", "")))
            c.will_set(self.base + "/alive", "offline", qos=1, retain=True)
            c.on_connect, c.on_message = self.joined, self.asked
            c.connect_async(str(a["mqtt_host"]), int(a.get("mqtt_port", 1883)), 60)
            c.loop_start()
            self.work = threading.Thread(target=self.loop, name="matrix_monitor", daemon=True)
            self.work.start()
            self.todo, self.live = queue.Queue(), {}
            self.hands = threading.Thread(target=self.pult, name="matrix_pult", daemon=True)
            self.hands.start()

        def terminate(self):
            self.stop.set()
            self.wake.set()
            self.todo.put(None)
            self.work.join(25)
            self.hands.join(12)
            self.bus.publish(self.base + "/alive", "offline", qos=1, retain=True).wait_for_publish(3)
            self.bus.loop_stop()
            self.bus.disconnect()

        # ---- брокер
        def joined(self, client, userdata, flags, reason, properties=None):
            if getattr(reason, "is_failure", False):
                self.log("брокер не принял вход: %s" % reason, level="WARNING")
                return
            for topic, body in self.entities():
                client.publish(topic, json.dumps(body, ensure_ascii=False), qos=1, retain=True)
            client.subscribe(self.base + "/set/+", 1)
            client.publish(self.base + "/alive", "online", qos=1, retain=True)
            self.show()

        def asked(self, client, userdata, m):
            what, v = m.topic.rsplit("/", 1)[1], m.payload.decode(errors="replace").strip()
            if m.retain:
                return                         # старое сообщение не должно ничего нажимать
            if what == "interval":
                try:
                    self.set["interval"] = min(60, max(1, int(float(v))))
                except ValueError:
                    return
            elif what in ("on", "notify") and v in ("ON", "OFF"):
                self.set[what] = v == "ON"
            elif what in PUSH or what in ("page", "brightness", "volume", "carousel", "quiet"):
                self.todo.put((what, v))
                return
            elif what != "now":
                return
            self.once = self.once or what == "now"
            self.save()
            self.show()
            self.wake.set()

        def entities(self):
            dev = {"identifiers": ["nickoscope_matrix_monitor"], "name": "Монитор панели", "manufacturer": "NickoScope", "model": "NickoScope-Matrix",
                   "configuration_url": "http://%s/" % self.panel.host}
            both = {"device": dev, "availability_topic": self.base + "/alive", "state_topic": self.base + "/state"}

            def one(kind, key, name, tpl, **more):
                return ("homeassistant/%s/matrix_monitor/%s/config" % (kind, key),
                        dict(both, name=name, unique_id="matrix_monitor_" + key, default_entity_id="%s.matrix_monitor_%s" % (kind, key), value_template="{{ %s }}" % tpl, **more))
            measure = {"state_class": "measurement"}
            live = {"state_topic": self.base + "/live"}

            def push(key, name, icon):
                return ("homeassistant/button/matrix_monitor/%s/config" % key, {"device": dev, "availability_topic": self.base + "/alive", "name": name, "unique_id": "matrix_monitor_" + key,
                        "default_entity_id": "button.matrix_monitor_" + key, "command_topic": self.base + "/set/" + key, "icon": icon})
            return [
                one("binary_sensor", "online", "Панель на связи", "'ON' if value_json.online else 'OFF'", device_class="connectivity"),
                one("binary_sensor", "problem", "Неисправность", "'ON' if value_json.troubles else 'OFF'", device_class="problem"),
                one("sensor", "status", "Состояние", "value_json.status", icon="mdi:clipboard-check-outline", json_attributes_topic=self.base + "/checks"),
                one("sensor", "event", "Последнее событие", "value_json.event", icon="mdi:history", json_attributes_topic=self.base + "/events"),
                one("sensor", "troubles", "Неисправностей", "value_json.troubles", icon="mdi:alert-circle-outline", **measure),
                one("sensor", "checked", "Последняя проверка", "value_json.checked", device_class="timestamp"),
                one("sensor", "firmware", "Прошивка", "value_json.version", icon="mdi:chip"),
                one("sensor", "uptime", "Работает без перезапуска", "value_json.uptime_h", unit_of_measurement="h", device_class="duration", **measure),
                one("sensor", "rssi", "Сигнал Wi-Fi", "value_json.rssi", unit_of_measurement="dBm", device_class="signal_strength", **measure),
                one("sensor", "memory", "Свободная память", "(value_json.memory or 0) / 1024", unit_of_measurement="KiB", device_class="data_size", suggested_display_precision=1, **measure),
                one("sensor", "answer", "Время ответа", "value_json.ms", unit_of_measurement="ms", device_class="duration", **measure),
                one("number", "interval", "Проверять каждые", "value_json.interval", command_topic=self.base + "/set/interval", min=1, max=60, step=1, mode="slider",
                    unit_of_measurement="min", icon="mdi:timer-cog-outline"),
                one("switch", "on", "Мониторинг", "'ON' if value_json.on else 'OFF'", command_topic=self.base + "/set/on", icon="mdi:eye"),
                one("switch", "notify", "Уведомления", "'ON' if value_json.notify else 'OFF'", command_topic=self.base + "/set/notify", icon="mdi:bell"),
                push("now", "Проверить сейчас", "mdi:refresh"),
                push("prev", "Ручка влево", "mdi:rotate-left"),
                push("next", "Ручка вправо", "mdi:rotate-right"),
                push("press", "Нажать ручку", "mdi:gesture-tap-button"),
                push("home", "Часы", "mdi:clock-digital"),
                push("quiet", "Выключить звук", "mdi:stop"),
                one("sensor", "page", "Экран", "value_json.page", icon="mdi:led-strip-variant", json_attributes_topic=self.base + "/live", **live),
                one("switch", "carousel", "Карусель экранов", "'ON' if value_json.carousel else 'OFF'", command_topic=self.base + "/set/carousel", icon="mdi:view-carousel", **live),
                one("number", "brightness", "Яркость", "value_json.brightness", command_topic=self.base + "/set/brightness", min=1, max=100, step=1, mode="slider", unit_of_measurement="%", icon="mdi:brightness-6", **live),
                one("number", "volume", "Громкость", "value_json.volume", command_topic=self.base + "/set/volume", min=0, max=100, step=1, mode="slider", unit_of_measurement="%", icon="mdi:volume-high", **live)]

        def choice(self, names):
            """Список экранов панели: свой выбор в Home Assistant, заново, когда экраны прибавились."""
            topic, body = self.entities()[0]
            body = {"device": body["device"], "availability_topic": self.base + "/alive", "state_topic": self.base + "/live", "command_topic": self.base + "/set/page", "name": "Открыть экран",
                    "unique_id": "matrix_monitor_choose", "default_entity_id": "select.matrix_monitor_choose", "value_template": "{{ value_json.page }}", "options": names, "icon": "mdi:monitor-dashboard"}
            self.bus.publish("homeassistant/select/matrix_monitor/choose/config", json.dumps(body, ensure_ascii=False), qos=1, retain=True)

        def pult(self):
            """Смотрит, что на экране, и делает, что просят."""
            shown, whole_at, names = None, 0, None
            while not self.stop.is_set():
                try:
                    job = self.todo.get(timeout=GLANCE_S)
                    if job is None:
                        return
                    try:
                        self.act(*job)
                    except Exception as e:
                        self.log("панель не послушалась (%s): %r" % (job[0], e), level="WARNING")
                    if not self.todo.empty():
                        continue               # ползунок ещё ведут
                    self.stop.wait(.6)
                    whole_at = 0
                except queue.Empty:
                    pass
                try:
                    whole = time.time() - whole_at > 60
                    self.live.update(self.panel.glance(whole))
                    if whole:
                        whole_at = time.time()
                    self.live["online"] = True
                except Exception:
                    self.live["online"] = False
                now = {k: v for k, v in self.live.items() if k != "pages"}
                if self.live.get("pages") and self.live["pages"] != names:
                    names = list(self.live["pages"])
                    self.choice(names)
                if now != shown:
                    shown = now
                    self.bus.publish(self.base + "/live", json.dumps(now, ensure_ascii=False), qos=1, retain=True)

        def act(self, what, v):
            p = self.panel
            if what in PUSH:
                p.raw("/api/ir/do?fn=" + PUSH[what], 8)
            elif what == "page":
                if v in getattr(p, "where", {}):
                    p.post("/api/panel", {"show": {"page": p.where[v]}})
            elif what == "carousel":
                p.post("/api/panel", {"carousel": {"enabled": v == "ON"}})
            elif what == "brightness":
                p.raw("/api/display/brightness?" + urllib.parse.urlencode({"value": min(100, max(1, int(float(v))))}), 8)
            elif what == "volume":
                p.post("/api/sound", {"op": "volume", "value": min(100, max(0, int(float(v))))})
            elif what == "quiet":
                p.post("/api/sound", {"op": "stop"})

        def show(self):
            p, bad = self.panel, self.panel.troubles()
            status = "выключен" if not self.set["on"] else "ждёт первой проверки" if not self.checked else "всё в порядке" if not bad else ("; ".join(bad))[:250]
            state = dict({"version": None, "uptime_h": None, "rssi": None, "memory": None, "ms": None}, **p.info)
            state.update(online=p.silent == 0 and bool(self.checked), troubles=len(bad), status=status, checked=self.checked, event=self.events[-1]["text"][:250] if self.events else "событий не было",
                         interval=self.set["interval"], on=self.set["on"], notify=self.set["notify"])
            put = lambda t, o: self.bus.publish(self.base + t, json.dumps(o, ensure_ascii=False), qos=1, retain=True)
            put("/checks", {"checks": p.table(), "silent": p.silent >= 2})
            put("/events", {"events": self.events[::-1]})
            put("/state", state)

        # ---- работа
        def loop(self):
            self.stop.wait(5)
            while not self.stop.is_set():
                if self.set["on"] or self.once:
                    self.once = False
                    try:
                        self.panel.round()
                        self.checked = time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime())
                        self.save()
                        self.show()
                    except Exception as e:
                        self.log("обход не удался: %r" % e, level="ERROR")
                at = time.time()
                while not self.stop.is_set() and not self.once and (not self.set["on"] or time.time() - at < self.set["interval"] * 60):
                    self.wake.wait(5)
                    self.wake.clear()

        def happened(self, text, bad):
            self.events = (self.events + [{"t": int(time.time()), "text": text, "bad": bool(bad)}])[-EVENTS:]
            self.log(text, level="WARNING" if bad else "INFO")
            if not (self.set["notify"] and (bad or "снова" in text)):
                return
            try:
                if self.bell:
                    self.call_service("notify/" + self.bell, title="Панель NickoScope", message=text)
                else:
                    self.call_service("persistent_notification/create", title="Панель NickoScope", message=text, notification_id="matrix_monitor")
            except Exception as e:
                self.log("уведомление не ушло: %r" % e, level="WARNING")

        def save(self):
            tmp = self.file + ".part"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump({"events": self.events, "set": self.set, "checked": self.checked, "panel": self.panel.state()}, f, ensure_ascii=False)
            os.replace(tmp, self.file)

if __name__ == "__main__":
    import sys
    p = Panel(sys.argv[1], lambda text, bad: print("СОБЫТИЕ" + (" (тревога)" if bad else ""), text))
    p.round()
    print(p.info)
    for r in p.table():
        print("%-20s %-3s %s" % (r["name"], "да" if r["ok"] and not r["wait"] else "НЕТ", r["text"]))
