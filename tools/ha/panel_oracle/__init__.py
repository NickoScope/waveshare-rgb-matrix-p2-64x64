"""Оракул панели: личный навык Алисы, который передаёт задания агенту панели."""
import importlib
import json
import logging

import voluptuous as vol
from homeassistant.components.http import HomeAssistantView
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.aiohttp_client import async_get_clientsession
import aiohttp

from . import bridge, screens, voices, watch

_LOGGER = logging.getLogger(__name__)
DOMAIN = "panel_oracle"
URL = "/api/panel_oracle"
HELLO = "Слушаю."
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
    # Правка этих файлов подхватывается перезагрузкой интеграции, без перезапуска Home Assistant.
    for m in (bridge, screens, voices, watch):
        await hass.async_add_executor_job(importlib.reload, m)
    cfg = {**entry.data, **entry.options}
    session = async_get_clientsession(hass)

    async def post(body, page="agent"):
        async with session.post("http://%s/api/%s" % (cfg["panel"], page), json={**body, "pin": cfg["pin"]},
                                timeout=aiohttp.ClientTimeout(total=10)) as r:
            return r.status, (await r.json(content_type=None) if r.status != 404 else {})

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

    def speakers():
        """Колонки Яндекса, с которыми есть местная связь или была: имя из Home Assistant."""
        reg, out = er.async_get(hass), []
        for s in hass.states.async_all("media_player"):
            e = reg.async_get(s.entity_id)
            if e and e.platform == "yandex_station":
                out.append({"id": s.entity_id, "name": s.name, "on": bool(s.attributes.get("alice_state"))})
        return sorted(out, key=lambda x: (not x["on"], x["name"]))

    async def say_mic(text, station, mic):
        if mic:
            oracle.opening = text
        await speak(text, station, mic)

    def station_for(app_id):
        s = stations.get(app_id)
        state = hass.states.get(s) if s else None
        return s if state and state.attributes.get("alice_state") else cfg["station"]

    async def at_once(text):
        return await screens.act(hass, text)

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
    if cfg.get("aloud", True):
        v = voices.Voices(lambda b: post(b, "alice"), speakers, say_mic, cfg["station"], _LOGGER.warning)
        entry.async_create_background_task(hass, v.run(), "panel_oracle speakers")
        entry.async_create_background_task(hass, watch.Watch(lambda b: post(b, "tasks"), v.aloud, _LOGGER.warning).run(), "panel_oracle tasks")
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

        if not command:
            return _reply(self, HELLO, True)
        if command in ("хватит", "стоп", "отмена", "выйти", "закончить", "ничего"):
            return _reply(self, "Хорошо.")
        # Служебный номер вместо речи разбирает bridge.ticket.
        text, more = await d["oracle"].heard(command, d["station_for"](app))
        return _reply(self, text, more)
