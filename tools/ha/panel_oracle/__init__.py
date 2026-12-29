"""Оракул панели: личный навык Алисы, который передаёт задания агенту панели."""
import asyncio
import importlib
import json
import logging

import voluptuous as vol
from homeassistant.components.http import HomeAssistantView
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.aiohttp_client import async_get_clientsession
import aiohttp

from . import bridge, screens

_LOGGER = logging.getLogger(__name__)
DOMAIN = "panel_oracle"
URL = "/api/panel_oracle"
HELLO = "Слушаю."
CHOOSE = "select.matrix_monitor_choose"          # список экранов держит монитор панели
STATIONS = "panel_oracle_stations.json"      # {application_id: media_player}, только на сервере


def _reply(view, text, more=False):
    return view.json({"version": "1.0", "response": {"text": text, "tts": text, "end_session": not more}})


def open_door(hass):
    """Адрес навыка. Яндекс проверяет его ещё при создании навыка, поэтому открывает и форма настройки."""
    if not hass.data.get(DOMAIN + "_door"):
        hass.data[DOMAIN + "_door"] = True
        hass.http.register_view(SkillView(hass))


async def async_setup(hass, config):
    open_door(hass)
    return True


async def async_setup_entry(hass, entry):
    # Правка этих двух файлов подхватывается перезагрузкой интеграции, без перезапуска Home Assistant.
    for m in (bridge, screens):
        await hass.async_add_executor_job(importlib.reload, m)
    cfg = {**entry.data, **entry.options}
    session = async_get_clientsession(hass)

    async def post(body):
        async with session.post("http://%s/api/agent" % cfg["panel"], json={**body, "pin": cfg["pin"]},
                                timeout=aiohttp.ClientTimeout(total=10)) as r:
            return r.status, await r.json(content_type=None)

    async def speak(text, station, more):
        kind = "dialog:%s:oracle" % cfg["skill"] if more else "text"
        await hass.services.async_call("media_player", "play_media", {
            "entity_id": station, "media_content_id": text, "media_content_type": kind}, blocking=True)

    def read():
        try:
            with open(hass.config.path(STATIONS), encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            return {}

    def talking():
        """Колонка, с которой сейчас говорят: у неё Алиса не в покое."""
        reg = er.async_get(hass)
        live = []
        for s in hass.states.async_all("media_player"):
            e = reg.async_get(s.entity_id)
            if e and e.platform == "yandex_station" and s.attributes.get("alice_state") not in (None, "IDLE", "unavailable"):
                live.append((s.last_updated, s.entity_id))
        return max(live)[1] if live else cfg["station"]

    def station_for(app_id):
        s = stations.get(app_id)
        state = hass.states.get(s) if s else None
        return s if state and state.attributes.get("alice_state") else cfg["station"]

    async def at_once(text):
        """Экран открывает сама панель: сразу и без Claude. None: это просьба к Оракулу."""
        now = hass.states.get(CHOOSE)
        hit = screens.find(text, now.attributes.get("options") or []) if now else None
        if not hit:
            return None
        kind, what, name = hit
        if now.state == "unavailable":
            return "Панель не отвечает."
        if kind == "button":
            await hass.services.async_call("button", "press", {"entity_id": "button.matrix_monitor_" + what}, blocking=True)
            return "Готово."
        await hass.services.async_call("select", "select_option", {"entity_id": CHOOSE, "option": what}, blocking=True)
        for _ in range(12):
            if hass.states.get(CHOOSE).state == what:
                return "Включила: %s." % name
            await asyncio.sleep(0.2)
        return "Команду отправила, но панель пока не переключилась."

    stations = await hass.async_add_executor_job(read)
    oracle = bridge.Oracle(post, speak, _LOGGER.warning, at_once=at_once)
    def remember(user):
        hass.config_entries.async_update_entry(entry, data={**entry.data, "user_id": user})

    hass.data[DOMAIN] = {"cfg": cfg, "oracle": oracle, "station_for": station_for, "remember": remember}

    async def ask(call):
        station = call.data.get("station") or talking()
        text, more = await oracle.heard(call.data["text"], station)
        await speak(text, station, more)

    async def listen(call):
        await speak(HELLO, call.data.get("station") or talking(), True)

    hass.services.async_register(DOMAIN, "ask", ask, vol.Schema({vol.Required("text"): cv.string, vol.Optional("station"): cv.entity_id}))
    hass.services.async_register(DOMAIN, "listen", listen, vol.Schema({vol.Optional("station"): cv.entity_id}))
    entry.async_on_unload(entry.add_update_listener(_changed))
    return True


async def _changed(hass, entry):
    d = hass.data.get(DOMAIN)
    if d and d["cfg"] == {**entry.data, **entry.options}:
        return                       # записан только хозяин: перезагрузка оборвала бы его первый вопрос
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass, entry):
    d = hass.data.pop(DOMAIN, None)
    if d:
        d["oracle"].stop()
    hass.services.async_remove(DOMAIN, "ask")
    hass.services.async_remove(DOMAIN, "listen")
    return True


class SkillView(HomeAssistantView):
    """Сюда Яндекс присылает речь. Чужой навык и чужой аккаунт получают только приветствие."""
    url = URL
    name = "api:panel_oracle"
    requires_auth = False

    def __init__(self, hass):
        self.hass = hass

    async def post(self, request):
        try:
            if (request.content_length or 0) > 65536:
                return _reply(self, HELLO)
            ev = await request.json()
            req, ses = ev["request"], ev["session"]
            command = (req.get("command") or "").strip()
            user = (ses.get("user") or {}).get("user_id")
            app = (ses.get("application") or {}).get("application_id")
        except (ValueError, KeyError, TypeError, AttributeError):
            return _reply(self, HELLO)
        if command == "ping":
            return _reply(self, "pong")
        d = self.hass.data.get(DOMAIN)
        if not d or not user or ses.get("skill_id") != d["cfg"].get("skill_id"):
            return _reply(self, HELLO)
        # Навык личный и номер его знает только хозяин: первый, кто заговорил, и есть хозяин. Остальным отказ.
        owner = d["cfg"].get("user_id")
        if not owner:
            d["cfg"]["user_id"] = owner = user
            d["remember"](user)
        if user != owner:
            return _reply(self, HELLO)

        # Колонка сама открыла разговор: отдать заготовленную фразу и слушать дальше.
        if (req.get("original_utterance") or "").upper().startswith("СКАЖИ НАВЫКУ"):
            key = ((req.get("nlu") or {}).get("tokens") or [""])[-1]
            ready = getattr(self.hass.data.get("yandex_dialogs"), "dialogs", {}).pop(key, None)
            return _reply(self, ready["tts"] if ready else HELLO, True)
        if not command:
            return _reply(self, HELLO, True)
        if command in ("хватит", "стоп", "отмена", "выйти", "закончить", "ничего"):
            return _reply(self, "Хорошо.")
        text, more = await d["oracle"].heard(command, d["station_for"](app))
        return _reply(self, text, more)
