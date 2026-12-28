"""Дашборд «LED-панель» в Home Assistant: создать или обновить. Запускается на сервере, внутри SSH-дополнения:

    ssh hassio@homeassistant.local 'sudo python3 - put' < matrix_dashboard.py      (check: только показать, что есть)

Говорит с Home Assistant его же WebSocket через Supervisor, ключом самого дополнения; ключ нигде не печатается. Только стандартная
библиотека. Прежний вид дашборда перед записью кладётся в /config/www/../nickoscope-matrix-dashboard.bak.json.
"""
import base64, json, os, socket, struct, sys

PATH, TITLE, ICON = "matrix-panel", "LED-панель", "mdi:led-strip-variant"
CARD = "/local/nickoscope-matrix/panel-card.js"
VERSION = sys.argv[2] if len(sys.argv) > 2 else "1"
M = "matrix_monitor_"

CHECKS = """{% set c = state_attr('sensor.matrix_monitor_status', 'checks') or [] %}
| | Проверка | Что говорит |
|:-:|:--|:--|
{% for x in c %}| {{ '🟢' if x.ok and not x.wait else '🟡' if x.wait else '🔴' }} | {{ x.name }} | {{ x.text | replace('|', '/') }}{% if not x.ok %}, с {{ x.since | timestamp_custom('%H:%M') }}{% endif %} |
{% endfor %}{% if not c %}| ⚪ | Проверок ещё не было | нажмите «Проверить сейчас» |
{% endif %}"""

EVENTS = """{% set e = state_attr('sensor.matrix_monitor_event', 'events') or [] %}{% for x in e[:15] %}{{ '🔴' if x.bad else '⚪' }} **{{ x.t | timestamp_custom('%d.%m %H:%M') }}** {{ x.text }}

{% endfor %}{% if not e %}Пока ничего не случалось.{% endif %}"""


def tile(entity, name=None, **more):
    return dict({"type": "tile", "entity": entity}, **(dict(more, name=name) if name else more))


def slider(entity, name, feature="numeric-input"):
    f = {"type": feature}
    if feature == "numeric-input":
        f["style"] = "slider"
    return tile(entity, name, features=[f], grid_options={"columns": "full"})


def heading(text, icon):
    return {"type": "heading", "heading": text, "icon": icon}


def graph(title, *entities):
    return {"type": "history-graph", "title": title, "hours_to_show": 24, "entities": [{"entity": e} for e in entities], "grid_options": {"columns": "full"}}


CONFIG = {"views": [
    {"title": "Панель", "path": "panel", "icon": "mdi:led-strip-variant", "type": "sections", "max_columns": 3, "sections": [
        {"type": "grid", "column_span": 2, "cards": [{"type": "custom:matrix-panel-card", "grid_options": {"columns": "full"}}]},
        {"type": "grid", "cards": [
            heading("Управление", "mdi:tune-variant"),
            dict(tile("select." + M + "choose", "Открыть экран", features=[{"type": "select-options"}]), grid_options={"columns": "full"}),
            slider("number." + M + "brightness", "Яркость"),
            slider("number." + M + "volume", "Громкость"),
            tile("switch." + M + "carousel", "Карусель", tap_action={"action": "toggle"}),
            tile("button." + M + "quiet", "Выключить звук", tap_action={"action": "toggle"}),
            heading("Состояние", "mdi:heart-pulse"),
            tile("sensor." + M + "status", "Надзор", grid_options={"columns": "full"}, tap_action={"action": "navigate", "navigation_path": "/%s/watch" % PATH}),
            tile("sensor." + M + "uptime", "Без перезапуска"),
            tile("sensor." + M + "firmware", "Прошивка"),
        ]},
    ]},
    {"title": "Надзор", "path": "watch", "icon": "mdi:eye", "type": "sections", "max_columns": 3, "sections": [
        {"type": "grid", "cards": [
            heading("Как следить", "mdi:timer-cog-outline"),
            slider("number." + M + "interval", "Проверять каждые"),
            tile("button." + M + "now", "Проверить сейчас", tap_action={"action": "toggle"}),
            tile("sensor." + M + "checked", "Проверено"),
            tile("switch." + M + "on", "Мониторинг", tap_action={"action": "toggle"}),
            tile("switch." + M + "notify", "Уведомления", tap_action={"action": "toggle"}),
            heading("Сейчас", "mdi:heart-pulse"),
            tile("binary_sensor." + M + "online", "Связь"),
            tile("sensor." + M + "troubles", "Неисправностей"),
            tile("sensor." + M + "rssi", "Сигнал Wi-Fi"),
            tile("sensor." + M + "memory", "Память"),
            tile("sensor." + M + "answer", "Ответ за"),
            tile("sensor." + M + "uptime", "Без перезапуска"),
        ]},
        {"type": "grid", "cards": [heading("Проверка всего", "mdi:clipboard-check-outline"), {"type": "markdown", "content": CHECKS, "grid_options": {"columns": "full"}}]},
        {"type": "grid", "cards": [heading("События", "mdi:history"), {"type": "markdown", "content": EVENTS, "grid_options": {"columns": "full"}},
                                   graph("Память, сутки", "sensor." + M + "memory"), graph("Сигнал Wi-Fi, сутки", "sensor." + M + "rssi"), graph("Время ответа, сутки", "sensor." + M + "answer")]},
    ]},
]}


class Socket:
    def __init__(self, token):
        s = self.s = socket.create_connection(("supervisor", 80), 15)
        key = base64.b64encode(os.urandom(16)).decode()
        s.sendall(("GET /core/websocket HTTP/1.1\r\nHost: supervisor\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\nAuthorization: Bearer %s\r\n\r\n" % (key, token)).encode())
        self.f = s.makefile("rb")
        if b" 101 " not in self.f.readline():
            sys.exit("Home Assistant не открыл WebSocket")
        while self.f.readline().strip():
            pass
        self.n = 0
        self.take()
        self.put({"type": "auth", "access_token": token})
        if self.take().get("type") != "auth_ok":
            sys.exit("Home Assistant не принял ключ дополнения")

    def put(self, o):
        b = json.dumps(o, ensure_ascii=False).encode()
        m = os.urandom(4)
        head = bytes([0x81]) + (bytes([0x80 | len(b)]) if len(b) < 126 else bytes([0xFE]) + struct.pack(">H", len(b)) if len(b) < 65536 else bytes([0xFF]) + struct.pack(">Q", len(b)))
        self.s.sendall(head + m + bytes(x ^ m[i % 4] for i, x in enumerate(b)))

    def take(self):
        whole = b""
        while True:
            a, b = self.f.read(2)
            n = b & 127
            n = struct.unpack(">H", self.f.read(2))[0] if n == 126 else struct.unpack(">Q", self.f.read(8))[0] if n == 127 else n
            d = self.f.read(n)
            if a & 15 in (0, 1):
                whole += d
                if a & 128:
                    return json.loads(whole)

    def ask(self, kind, **more):
        self.n += 1
        self.put(dict(more, id=self.n, type=kind))
        while True:
            a = self.take()
            if a.get("id") == self.n and a.get("type") == "result":
                if not a["success"]:
                    raise RuntimeError("%s: %s" % (kind, a["error"].get("message")))
                return a["result"]


def main():
    token = os.environ.get("SUPERVISOR_TOKEN") or open("/run/s6/container_environment/SUPERVISOR_TOKEN").read().strip()
    w = Socket(token)
    boards = {b["url_path"]: b for b in w.ask("lovelace/dashboards/list")}
    res = [r for r in w.ask("lovelace/resources") if r["url"].split("?")[0] == CARD]
    print("дашборд:", "есть" if PATH in boards else "нет", "| карточка:", res[0]["url"] if res else "нет")
    if sys.argv[1:2] != ["put"]:
        return
    if PATH in boards:
        try:
            with open("/config/nickoscope-matrix-dashboard.bak.json", "w", encoding="utf-8") as f:
                json.dump(w.ask("lovelace/config", url_path=PATH), f, ensure_ascii=False)
        except RuntimeError:
            pass
    else:
        w.ask("lovelace/dashboards/create", url_path=PATH, title=TITLE, icon=ICON, show_in_sidebar=True, require_admin=False, mode="storage")
    url = CARD + "?v=" + VERSION
    if res:
        w.ask("lovelace/resources/update", resource_id=res[0]["id"], res_type="module", url=url)
    else:
        w.ask("lovelace/resources/create", res_type="module", url=url)
    w.ask("lovelace/config/save", url_path=PATH, config=CONFIG)
    print("записано: /%s, карточка %s" % (PATH, url))


main()
