"""Голос Home Assistant: русская речь для плееров Music Assistant и для динамика самой панели."""
from homeassistant.components import tts

ORDER = ("piper", "cloud")          # Piper свой, дома и быстрый; дальше облако, потом любой, кто знает русский


def engines(hass):
    """[(голос, язык)] по порядку предпочтения."""
    out = []
    for s in hass.states.async_all("tts"):
        e = hass.data[tts.DATA_COMPONENT].get_entity(s.entity_id) if tts.DATA_COMPONENT in hass.data else None
        lang = next((x for x in (e.supported_languages if e else []) if x.lower().startswith("ru")), None)
        if lang and s.state != "unavailable":
            out.append((next((i for i, k in enumerate(ORDER) if k in s.entity_id), len(ORDER)), s.entity_id, lang))
    return [(e, lang) for _, e, lang in sorted(out)]


async def sound(hass, text):
    """(вид, байты) или None. Отказал один голос, пробуем следующий."""
    for engine, lang in engines(hass):
        try:
            return await tts.async_get_media_source_audio(hass, tts.generate_media_source_id(hass, text, engine, lang))
        except Exception:  # noqa: BLE001
            continue
    return None


async def announce(hass, text, player):
    last = None
    for engine, lang in engines(hass):
        try:
            await hass.services.async_call("tts", "speak", {"entity_id": engine, "media_player_entity_id": player, "message": text, "language": lang}, blocking=True)
            return
        except Exception as e:  # noqa: BLE001
            last = e
    raise last or OSError("no Russian voice")
