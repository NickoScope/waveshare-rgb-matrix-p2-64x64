# Draft: two replies to mrcodetastic in discussion #962

Status: DRAFT, not posted. Post only on the owner's «отправляй».

Written 2027-01-01 at the owner's word: tell about the SDK and, in detail, about
the agent built into the firmware, with links.

**Where:** https://github.com/mrcodetastic/ESP32-HUB75-MatrixPanel-DMA/discussions/962,
each as a reply under the comment it answers:

- reply 1 under [the comment of 2026-10-22](https://github.com/mrcodetastic/ESP32-HUB75-MatrixPanel-DMA/discussions/962#discussioncomment-19121307) (Lua);
- reply 2 under [the comment of 2026-11-26](https://github.com/mrcodetastic/ESP32-HUB75-MatrixPanel-DMA/discussions/962#discussioncomment-19934585) (PSRAM in 3.1.1).

**Why two.** The PSRAM result is what the library's author can use. Under a long
story about Lua it would be lost.

## Where the facts come from

| Fact | Source |
|---|---|
| mrcodetastic forked our firmware 23 s after the first comment | `gh api repos/mrcodetastic/AnimatedPixelClock`, 2027-01-01 |
| 35 effects in the gallery | `gallery/index.json` on `main`, 2027-01-01 |
| SDK: 27 MCP tools, an effect on the panel in about a second | `tools/agent/README.md` on `main` |
| The agent: trial of a scene, 60 ms, two returns; $0.03-0.045 a question, $0.085 with a search; 20 questions and 5 searches a day | `src/agent/README.md`, `panel_config.h` on `feat/claude-agent` |
| The agent answers in Russian; the web pages are in both languages | `panel_guide.cpp`, 10.36 |
| The agent is in no release: the latest is v2.7.14, and `main` has no `src/agent` | GitHub, 2027-01-01 |
| The PSRAM trial of 2026-12-26 | [docs/46](../46-sense-firmware.md), «Опыт: драйвер HUB75 3.1.3» |

Check before posting: that the links open, that the agent is still on
`feat/claude-agent`, and the number of effects.

## Reply 1, English, as it would be posted

Thank you, and sorry for the slow reply! Hearing this from you means a lot, the whole thing stands on your library.

I saw you forked the firmware, so here is where the Lua part is now.

**Effects.** An effect is one .lua file. You upload it over Wi-Fi and it runs about a second later, no build and no flash. There is a gallery with 35 of them, and the panel's web page can install them from there:
https://github.com/NickoScope/AnimatedPixelClock/tree/main/gallery

**SDK.** It is an MCP server plus a few command line tools, so Claude Code, Codex or any other MCP client can write effects for the panel. The AI reads which drawing functions exist, writes the script, checks it against the panel's own rules, previews it in a simulator on the computer, and then puts it on the panel. You don't need the hardware to start:
https://github.com/NickoScope/AnimatedPixelClock/tree/main/tools/agent

**The agent inside the firmware.** This is the newest part, and the one I enjoy most. The ESP32-S3 talks to the Claude API by itself, with no computer or server of mine in between. You ask a question from your phone, and it answers with a text and an animated drawing made for that question. Ask why Saturn has rings, and it draws Saturn.

The drawing is a small Lua program that Claude writes on the spot. The panel first tries it off screen, on several frames. If it fails or takes more than 60 ms a frame, it goes back to Claude to be fixed, twice at most. If you like the result, you can keep it as a permanent screen, and it becomes a normal .lua effect.

It can also:
- use live data: aircraft overhead, weather, room sensors, web search;
- remember things, with notes on the SD card that you can read and delete;
- do things on a schedule or on an event, like "remind me tomorrow at 9";
- use a small camera module (XIAO ESP32S3 Sense), if one is connected.

A few honest notes. You need your own Anthropic API key, and a question with a drawing costs me about 3 to 5 cents, so there is a daily limit and a PIN. The key is stored in flash unencrypted. The web pages are in English and Russian, but the agent itself answers in Russian for now. And it is not in a release yet, it lives in a branch:

How it works: https://github.com/NickoScope/AnimatedPixelClock/blob/feat/claude-agent/src/agent/README.md
Overview with pictures: https://github.com/NickoScope/AnimatedPixelClock/blob/feat/claude-agent/README.md#ask-claude

If you try any of it, I'd love to hear what you think.

Nikolay

## Reply 2, English, as it would be posted

Thank you for this, I tried it. Same board, 128x64, 8-bit, double-buffered, arduino-esp32 2.0.17, library 3.1.3:

| | Free internal heap | Refresh rate (calculated) |
|---|---|---|
| 3.0.14, buffers in internal SRAM | ~37 KB | 84 Hz |
| 3.1.3, buffers in internal SRAM | ~37 KB | 71 Hz |
| 3.1.3, SPIRAM_DMA_BUFFER | ~170 KB | 102 Hz |

That is a huge difference for us, and the TLS error I had before (-9984) did not come back.

I had one crash in about 15 minutes, though: heap_caps_free called from mbedtls_mpi_free during certificate verification, with a corrupted block in PSRAM. I don't know the cause, and I can't say it is the library. It may well be our code. I tested one guess, two cores doing cache writeback at the same time, by running SHA and AES in a loop on the panel, and got no errors.

One more thing I noticed: with the buffers in PSRAM, one software restart hung until the watchdog fired. Calling stopDMAoutput() before the restart fixed it.

For now I am back on 3.0.14, and a longer run with 3.1.3 is on my list. If you have an idea where to look, or want me to log something during that run, tell me.

Nikolay

## Русский перевод (для владельца, не публикуется)

### Ответ 1, под комментарием от 22 октября

Спасибо, и извини за поздний ответ! Услышать это от тебя очень приятно: всё держится на твоей библиотеке.

Я увидел твой форк прошивки, поэтому расскажу, что сейчас есть по части Lua.

**Эффекты.** Эффект это один файл .lua. Загружаешь его по Wi-Fi, и примерно через секунду он работает, без сборки и прошивки. Есть галерея, в ней 35 эффектов, и веб-страница панели умеет ставить их оттуда:
(ссылка на галерею)

**SDK.** Это MCP-сервер и несколько утилит командной строки, чтобы Claude Code, Codex или любой другой MCP-клиент мог писать эффекты для панели. ИИ читает, какие есть функции рисования, пишет скрипт, проверяет его по правилам самой панели, смотрит результат в симуляторе на компьютере и потом ставит на панель. Чтобы начать, железо не нужно:
(ссылка на SDK)

**Агент внутри прошивки.** Это самая новая часть и моя любимая. ESP32-S3 сам обращается к Claude API, без моего компьютера или сервера посередине. Задаёшь вопрос с телефона, а в ответ приходит текст и анимированный рисунок, сделанный под этот вопрос. Спросишь, почему у Сатурна кольца, и он нарисует Сатурн.

Рисунок это маленькая программа на Lua, которую Claude пишет на ходу. Панель сначала пробует её вне экрана, на нескольких кадрах. Если она падает или тратит больше 60 мс на кадр, она возвращается к Claude на исправление, не больше двух раз. Если результат понравился, его можно оставить постоянным экраном, и он становится обычным эффектом .lua.

Ещё он умеет:
- брать живые данные: самолёты над головой, погоду, датчики в комнате, поиск в сети;
- запоминать: заметки лежат на SD-карте, их можно читать и удалять;
- делать дела по расписанию или по событию, например «напомни завтра в 9»;
- пользоваться маленьким модулем с камерой (XIAO ESP32S3 Sense), если он подключён.

Несколько честных замечаний. Нужен свой ключ Anthropic API, вопрос с рисунком обходится мне примерно в 3–5 центов, поэтому есть дневной предел и PIN. Ключ лежит во флеш-памяти незашифрованным. Веб-страницы на английском и русском, но сам агент пока отвечает по-русски. И в релизе его ещё нет, он живёт в ветке:

(ссылки: как он устроен; обзор с картинками)

Если что-нибудь попробуешь, буду рад узнать, что ты думаешь.

Николай

### Ответ 2, под комментарием от 26 ноября

Спасибо, я попробовал. Та же плата, 128x64, 8 бит, двойная буферизация, arduino-esp32 2.0.17, библиотека 3.1.3:

| | Свободно внутренней памяти | Частота обновления (расчётная) |
|---|---|---|
| 3.0.14, буферы во внутренней SRAM | ~37 КБ | 84 Гц |
| 3.1.3, буферы во внутренней SRAM | ~37 КБ | 71 Гц |
| 3.1.3, SPIRAM_DMA_BUFFER | ~170 КБ | 102 Гц |

Для нас это огромная разница, и прежняя ошибка TLS (-9984) не вернулась.

Но примерно за 15 минут был один сбой: heap_caps_free из mbedtls_mpi_free при проверке сертификата, испорчен блок в PSRAM. Причину я не знаю и не могу сказать, что дело в библиотеке. Вполне возможно, что в нашем коде. Одну догадку, что два ядра одновременно сбрасывают кэш, я проверил: гонял на панели SHA и AES по кругу, ошибок не было.

Ещё заметил: с буферами в PSRAM один программный перезапуск завис, пока не сработал сторожевой таймер. Вызов stopDMAoutput() перед перезапуском это исправил.

Пока я вернулся на 3.0.14, длинный прогон с 3.1.3 у меня в планах. Если есть мысль, где искать, или нужно что-то записать во время этого прогона, скажи.

Николай
