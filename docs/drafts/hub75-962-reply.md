# Draft: two replies to mrcodetastic in discussion #962

Status: DRAFT, not posted. Post only on the owner's «отправляй».

Written 2027-01-01 at the owner's word: tell about the SDK and, in detail, about
the agent built into the firmware, with links; then also about the Sense module,
briefly and in plain words, without long dashes or repetition.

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
| The Sense module: camera, films with sound, microphone, faces, climate, radar, strip | README of `feat/claude-agent`, «The Sense module»; `FUNCTIONS.md` 20-24 |
| The agent is in no release: the latest is v2.7.14, and `main` has no `src/agent` | GitHub, 2027-01-01 |
| The PSRAM trial of 2026-12-26 | [docs/46](../46-sense-firmware.md), «Опыт: драйвер HUB75 3.1.3» |

Check before posting: that the links open, that the agent is still on
`feat/claude-agent`, and the number of effects.

## Reply 1, English, as it would be posted

Thank you, and sorry for the slow reply! Your library does all the heavy lifting here, so this means a lot.

I saw your fork, so here is what we have now.

**Lua effects.** One effect is one .lua file. You send it over Wi-Fi and it runs about a second later, without a build. The gallery has 35 of them, and you can install them from the panel's web page:
https://github.com/NickoScope/AnimatedPixelClock/tree/main/gallery

**SDK for AI agents.** An MCP server and a few scripts. Claude Code or Codex can write an effect, check it, preview it in a simulator on the computer and send it to the panel. You can start without any hardware:
https://github.com/NickoScope/AnimatedPixelClock/tree/main/tools/agent

**An agent inside the firmware.** You ask a question from your phone, the ESP32 calls the Claude API itself, and the answer comes with an animated drawing. Ask why Saturn has rings, and it draws Saturn. Each drawing is a small Lua program written for that question. The panel tries it off screen first and sends it back for fixing if it fails or runs too slowly. A good one can stay as a permanent screen. The agent also searches the web, remembers what you tell it and can remind you about things:
https://github.com/NickoScope/AnimatedPixelClock/blob/feat/claude-agent/src/agent/README.md

**A camera module.** We added a XIAO ESP32S3 Sense, connected to the panel by wires. It takes photos, records short films with sound and shows a live picture on the LEDs. Its microphone feeds the music visualizer. It can recognise people you have introduced to it, and that part runs locally. It also reads a climate sensor and a presence radar, and lights an LED strip inside the case. The agent can use most of this, so you can ask it to look around and tell you what it sees:
https://github.com/NickoScope/AnimatedPixelClock/blob/feat/claude-agent/README.md#the-sense-module-optional

The agent and the camera module are still in a branch, not in a release. The agent needs your own Anthropic key, a question with a drawing costs me 3 to 5 cents, and for now it answers only in Russian.

If you try any of it, tell me how it went!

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

Спасибо, и извини за поздний ответ! Вся тяжёлая работа здесь на твоей библиотеке, поэтому мне особенно приятно.

Я увидел твой форк, поэтому расскажу, что у нас есть сейчас.

**Эффекты на Lua.** Один эффект это один файл .lua. Отправляешь его по Wi-Fi, и через секунду он работает, без сборки. В галерее их 35, ставить можно прямо с веб-страницы панели:
(ссылка на галерею)

**SDK для ИИ-агентов.** MCP-сервер и несколько скриптов. Claude Code или Codex может написать эффект, проверить его, посмотреть в симуляторе на компьютере и отправить на панель. Начать можно вообще без железа:
(ссылка на SDK)

**Агент внутри прошивки.** Задаёшь вопрос с телефона, ESP32 сам обращается к Claude API, и ответ приходит с анимированным рисунком. Спросишь, почему у Сатурна кольца, и он нарисует Сатурн. Каждый рисунок это маленькая программа на Lua, написанная под этот вопрос. Панель сначала пробует её вне экрана и возвращает на исправление, если она падает или работает слишком медленно. Удачный рисунок можно оставить постоянным экраном. Ещё агент ищет в сети, запоминает, что ему сказали, и может напомнить о делах:
(ссылка на описание агента)

**Модуль с камерой.** Мы добавили XIAO ESP32S3 Sense, он подключён к панели проводами. Он делает фотографии, снимает короткие ролики со звуком и показывает живую картинку на светодиодах. Его микрофон питает музыкальный визуализатор. Он узнаёт людей, которых ему представили, и это работает локально. Ещё он читает датчик климата и радар присутствия и зажигает светодиодную ленту внутри корпуса. Агент умеет пользоваться почти всем этим: можно попросить его осмотреться и рассказать, что он видит:
(ссылка на раздел о Sense)

Агент и модуль с камерой пока в ветке, не в релизе. Агенту нужен свой ключ Anthropic, вопрос с рисунком обходится мне в 3–5 центов, и отвечает он пока только по-русски.

Если что-нибудь попробуешь, расскажи, как получилось!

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
