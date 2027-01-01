# Two replies to mrcodetastic in discussion #962

Status: POSTED 2027-01-01 23:44 on the owner's «отправляй оба на английском»:
[reply 1](https://github.com/mrcodetastic/ESP32-HUB75-MatrixPanel-DMA/discussions/962#discussioncomment-20996833), [reply 2](https://github.com/mrcodetastic/ESP32-HUB75-MatrixPanel-DMA/discussions/962#discussioncomment-20996834).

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

Thank you, and sorry for the slow reply! I saw your fork, so here is what we have now.

- **[Lua effects](https://github.com/NickoScope/AnimatedPixelClock/tree/main/gallery).** One .lua file, sent over Wi-Fi, runs in about a second. There are 35 in the gallery.
- **[SDK](https://github.com/NickoScope/AnimatedPixelClock/tree/main/tools/agent).** An MCP server that lets Claude Code or Codex write an effect, test it in a simulator and send it to the panel. No hardware needed to start.
- **[Built-in agent](https://github.com/NickoScope/AnimatedPixelClock/blob/feat/claude-agent/src/agent/README.md).** Ask a question from your phone. The ESP32 calls the Claude API itself and shows the answer with an animated drawing, which is a Lua program written for that question.
- **[Sense module](https://github.com/NickoScope/AnimatedPixelClock/blob/feat/claude-agent/README.md#the-sense-module-optional).** A XIAO ESP32S3 Sense adds a camera, a microphone, face recognition, room sensors and an LED strip. The agent can use them.

The agent and the Sense module are in a branch for now, not in a release. The agent needs your own Anthropic key and answers only in Russian so far.

If you try any of it, tell me how it went!

Nikolay

## Reply 2, English, as it would be posted

Thank you, I tried 3.1.3 on the same board (128x64, 8-bit, double-buffered):

| | Free internal heap | Calculated refresh |
|---|---|---|
| 3.0.14, internal SRAM | ~37 KB | 84 Hz |
| 3.1.3, internal SRAM | ~37 KB | 71 Hz |
| 3.1.3, PSRAM | ~170 KB | 102 Hz |

The old TLS error is gone. But I got one crash in about 15 minutes: heap_caps_free from mbedtls_mpi_free, with a corrupted block in PSRAM. I don't know the cause, it may be our code.

Also, one software restart hung until the watchdog fired. Calling stopDMAoutput() first fixed that.

I am back on 3.0.14 for now and plan a longer test. Is there anything I should log?

Nikolay

## Русский перевод (для владельца, не публикуется)

### Ответ 1, под комментарием от 22 октября

Спасибо, и извини за поздний ответ! Я увидел твой форк, поэтому расскажу, что у нас есть сейчас.

- **Эффекты на Lua.** Один файл .lua, отправляется по Wi-Fi и работает примерно через секунду. В галерее их 35.
- **SDK.** MCP-сервер, с которым Claude Code или Codex может написать эффект, проверить его в симуляторе и отправить на панель. Чтобы начать, железо не нужно.
- **Встроенный агент.** Задаёшь вопрос с телефона. ESP32 сам обращается к Claude API и показывает ответ с анимированным рисунком. Рисунок это программа на Lua, написанная под этот вопрос.
- **Модуль Sense.** XIAO ESP32S3 Sense добавляет камеру, микрофон, узнавание лиц, датчики в комнате и светодиодную ленту. Агент умеет ими пользоваться.

Агент и модуль Sense пока в ветке, не в релизе. Агенту нужен свой ключ Anthropic, и отвечает он пока только по-русски.

Если что-нибудь попробуешь, расскажи, как получилось!

Николай

### Ответ 2, под комментарием от 26 ноября

Спасибо, я попробовал 3.1.3 на той же плате (128x64, 8 бит, двойная буферизация):

| | Свободно внутренней памяти | Расчётная частота |
|---|---|---|
| 3.0.14, внутренняя SRAM | ~37 КБ | 84 Гц |
| 3.1.3, внутренняя SRAM | ~37 КБ | 71 Гц |
| 3.1.3, PSRAM | ~170 КБ | 102 Гц |

Прежней ошибки TLS больше нет. Но примерно за 15 минут был один сбой: heap_caps_free из mbedtls_mpi_free, испорчен блок в PSRAM. Причину я не знаю, возможно, дело в нашем коде.

Ещё один программный перезапуск завис до сторожевого таймера. Помогло вызвать перед ним stopDMAoutput().

Пока я вернулся на 3.0.14 и планирую прогон подольше. Что мне стоит записать?

Николай
