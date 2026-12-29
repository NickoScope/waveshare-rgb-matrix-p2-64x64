"""Настройка: PIN вводит хозяин. Навык создан в консоли Яндекс Диалогов, сюда вписывают его номер."""
import re

import voluptuous as vol
from homeassistant.config_entries import ConfigFlow, OptionsFlow
from homeassistant.core import callback
from homeassistant.helpers import selector

from . import DOMAIN, open_door

UUID = r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}"
PASSWORD = selector.TextSelector(selector.TextSelectorConfig(type=selector.TextSelectorType.PASSWORD))


class PanelOracleFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return PanelOracleOptions()

    async def async_step_user(self, user_input=None):
        open_door(self.hass)
        errors = {}
        if user_input:
            skill_id = re.search(UUID, user_input["skill_id"].lower())
            if not re.fullmatch(r"\d{4,12}", user_input["pin"]):
                errors["pin"] = "bad_pin"
            elif not skill_id:
                errors["skill_id"] = "bad_skill"
            else:
                return self.async_create_entry(title=user_input["skill"], data={**user_input, "skill_id": skill_id[0]})
        form = vol.Schema({
            vol.Required("pin"): PASSWORD,
            vol.Required("skill", default="Оракул Панели"): str,
            vol.Required("skill_id"): str,
            vol.Required("panel", default="192.168.4.107"): str,
            vol.Required("station"): selector.EntitySelector(selector.EntitySelectorConfig(domain="media_player", integration="yandex_station")),
        })
        if user_input:
            form = self.add_suggested_values_to_schema(form, {k: v for k, v in user_input.items() if k != "pin"})
        return self.async_show_form(step_id="user", data_schema=form, errors=errors)


class PanelOracleOptions(OptionsFlow):
    """Шестерёнка у интеграции: сменить PIN, адрес панели и колонку. Навык при этом остаётся прежним."""

    async def async_step_init(self, user_input=None):
        errors = {}
        if user_input:
            if re.fullmatch(r"\d{4,12}", user_input["pin"]):
                return self.async_create_entry(data=user_input)
            errors["pin"] = "bad_pin"
        now = {**self.config_entry.data, **self.config_entry.options}
        return self.async_show_form(step_id="init", errors=errors, data_schema=vol.Schema({
            vol.Required("pin"): PASSWORD,
            vol.Required("panel", default=now["panel"]): str,
            vol.Required("station", default=now["station"]): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="media_player", integration="yandex_station")),
        }))
