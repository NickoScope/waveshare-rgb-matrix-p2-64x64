"""Настройка: PIN вводит хозяин. Навык создаёт yandex_dialogs, под его же аккаунтом Яндекса."""
import re

import voluptuous as vol
from homeassistant.config_entries import ConfigFlow
from homeassistant.helpers import selector
from homeassistant.helpers.network import NoURLAvailableError, get_url

from . import DOMAIN, URL, open_door

PASSWORD = selector.TextSelector(selector.TextSelectorConfig(type=selector.TextSelectorType.PASSWORD))


class PanelOracleFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        open_door(self.hass)
        accounts = {e.entry_id: e.title for e in self.hass.config_entries.async_entries("yandex_station")}
        if not accounts:
            return self.async_abort(reason="no_account")
        errors, why = {}, ""
        if user_input:
            if not re.fullmatch(r"\d{4,12}", user_input["pin"]):
                errors["pin"] = "bad_pin"
            else:
                try:
                    base = get_url(self.hass, require_ssl=True, allow_internal=False, prefer_cloud=True)
                except NoURLAvailableError:
                    errors["base"] = "no_url"
            if not errors:
                from custom_components.yandex_dialogs.utils import create_dialog
                account = self.hass.config_entries.async_get_entry(user_input["account"])
                r = await create_dialog(self.hass, user_input["skill"].strip(), base + URL, account.data["cookie"])
                if "error" in r:
                    errors["base"], why = "skill", "%s %s" % (r["error"], r.get("url", ""))
                else:
                    return self.async_create_entry(title=user_input["skill"], data={
                        "panel": user_input["panel"], "pin": user_input["pin"], "station": user_input["station"],
                        "skill": user_input["skill"].strip(), "user_id": r["user_id"], "skill_id": r["url"].rstrip("/").rsplit("/", 1)[-1]})
        form = vol.Schema({
            vol.Required("pin"): PASSWORD,
            vol.Required("skill", default="Оракул Панели"): str,
            vol.Required("panel", default="192.168.4.107"): str,
            vol.Required("station"): selector.EntitySelector(selector.EntitySelectorConfig(domain="media_player", integration="yandex_station")),
            vol.Required("account", default=next(iter(accounts))): vol.In(accounts),
        })
        if user_input:
            form = self.add_suggested_values_to_schema(form, {k: v for k, v in user_input.items() if k != "pin"})
        return self.async_show_form(step_id="user", data_schema=form, errors=errors, description_placeholders={"why": why})
