# 36. Debts and plan

One list of what is owed and what comes next. Each item links to the document
that holds its detail; this file does not repeat that detail. Newest decisions
first. Started 2026-09-23 at the owner's request: "запиши в долги и план работы".

## Plan: next up, in the owner's order

| # | What | Status | Detail |
|---|---|---|---|
| P1 | **System corners on every screen.** Left: A/M, the carousel on (auto) or the pages changed by hand (manual). Right: a Wi-Fi icon coloured by signal level. While the remote is received, the right corner blinks a red dot instead of the icon. | **done** 2026-09-23 21:34, the owner: "работает". main b0684a4, in 2.5.8 (dev). The "entered" mark moved into the left corner as an amber arrow | AGENTS.md "The system corners"; `src/display/sys_corners.h` |
| P2 | **The panel in Home Assistant over MQTT discovery.** One device with its availability (LWT) and these entities: <ul><li>`light`: display on/off and brightness</li><li>`select`: page and clock style</li><li>`switch`: carousel</li><li>`number`: slot time</li><li>`button`: next and previous</li><li>`text`: notification</li><li>sensors: now showing, mode</li><li>diagnostics: version, uptime, RSSI, heap, DMA free, link recoveries, alloc fails, reset reason</li><li>`update`: `latest_version` published by the panel</li></ul> The firmware already knows every one of these values (`/api/status`, `/api/panel`, `/api/info`). The HA dashboard `/led-panel/panel` has sections waiting for them. | **later**, the owner's word 2026-09-23 21:19 ("так сделаем, но позже") | HANDOFF 2026-09-23 21:15; the dashboard agent's report |
| P3 | **Release 2.5.8.** Contents so far: the remote's arrows and brightness step once per press; the remote's brightness is kept across a reboot; brightness readings in `/api/info`. P1 is in it. | **released** 2026-09-23 21:49: https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.5.8; the flasher serves it | [24](24-ir-remote.md) "Soldered and tried" |
| P4 | **A bare HLK-LD2450 module wired straight to the panel over UART.** This is the radar module alone, with its own UART and no ESP32; the MTR-1 stays on Home Assistant.<ul><li>Wiring: radar TX to **IO45** (the panel's RX); radar RX to **IO46** (the panel's TX, only if the panel will configure the radar); GND to U8; **5 V** from the panel's power input, because U8 has only 3V3.</li><li>Link: 256 000 baud, 3.3 V logic, 10 Hz.</li><li>Firmware: an LD2450 frame parser feeding the presence seam (`presence.cpp` `Report[]`). The room radar and the aquarium do not change.</li></ul> Freed by the owner's word that the encoder will not be fitted again (2026-09-23 21:50). | planned: HW deep-dive against the datasheet before any code | [26](26-mtr1-direct-link.md) §5 (the old "no free pin" verdict no longer holds); [11](11-control-and-pins.md) (IO45/IO46 straps, 10 kΩ pull-downs); [16](16-presence-radar.md) (LD2450: 5 V, 120 mA average, UART 256 000, 3.3 V) |
| P5 | **Release 2.5.9.** In it: the upload trial (the panel refuses a Lua file that would not run); the world clock's home city from the knob and the remote. | **released** 2026-09-23 22:38: https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.5.9 | HANDOFF 2026-09-23 22:25 |
| P6 | **The agent's gallery and ours are two different things.** OpenClaw keeps its screens in its own `~/screens-gallery` (with SCOREBOARD.md) and believes "Nikolay copies the best to GitHub himself". It does not use `gallery_publish`, so the 21:00 sync finds nothing. Choose one: tell the agent to publish through `gallery_publish` (sent via AgentMQ 22:31), or teach `sync` to read `~/screens-gallery` | open, the owner to choose | HANDOFF 2026-09-23 |

## Decided, not to reopen without a reason

- **2026-09-23, the owner: native screens stay native.** The idea of moving
  the author's clock styles and the data boards to Lua was weighed and
  dropped.
  - They work, and there is room: the image is 2.2 MB of a 4.5 MB OTA slot.
  - Rewriting working code risks speed (px calls, docs/AGENTS.md costs),
    knob and remote controls, and looks, for little gain.
  - **New screens are Lua**, through the gallery and the upload trial.
  - An existing native screen moves only if there is a concrete reason to
    change that screen.

- **2026-09-24, the owner: releases only after architectural changes.**
  Gallery screens, docs and tools are committed and pushed, and that is all.
  A tag, a GitHub Release and the flasher come only for a change in how the
  firmware works, on his go.

## Debts: open, known, not forgotten

| # | Debt | Where it is written |
|---|---|---|
| D-A | The audio visualizer on the onboard mics hangs the panel. The mics stay off until the cause is found; the debts D1–D11 are listed there, starting with D1 | [22](22-audio-visualizer-onboard-mic.md) §12.3 |
| D-B | Lua sound (D11 there): first question, is there a speaker at all | [34](34-lua-sound.md) |
| D-C | Radio memory: the single-frame experiment is parked, double buffering stays | HANDOFF 2026-09-23 09:45; [03](03-firmware.md) |
| D-D | Yacht radar: 17.5 KB outside the lock; MQTT's blocking connect; OTA not taking the lock | HANDOFF "Open debts, unchanged" |
| D-E | Portal 503s under load, and the portal served from `loop()` freezing the display 0.2–0.3 s | [22](22-audio-visualizer-onboard-mic.md) D8 |
| D-F | Effects backlog: the index-addressed switch race is closed with `name`; left open are `keep[512]` on the stack and `rbStn` with the same `putString("")` return check | [35](35-effects-carousel-and-gallery.md) "Backlog" |
| D-G | The IR receiver on GPIO0 has two open items. (1) "A remote pressed during a reset lands in download mode" was not provoked yet. (2) The owner's wiring photos are still to come | [24](24-ir-remote.md) |
| D-H | The rail favourites were found empty on 2026-09-23. They are restored, but the cause is unknown (an NVS wipe? a full flash?). The list lives in docs/29 | [29](29-panel-control-map.md) |
| D-I | Font tables are duplicated across translation units; the Picopixel licence note; a no-PSRAM macro host test; the ambient file reopen; the S3-Zero boot of `psramInit` | HANDOFF 2026-09-23 (the system font) |
| D-J | **Closed 2026-09-23 in 2.6.0:** no effects compiled in, 36 upload slots, the seven former built-ins in the gallery and on the owner's panel. The drift check keeps the copies in tools/luasim/scripts and gallery/ in step | docs/drafts/release-v2.6.0.md |
| D-K | The agent's routine does not publish to its gallery. It is safe to add now (staging plus sync) | HANDOFF 2026-09-23 19:25 |

## План работ, 2026-12-27

Заменяет план от 26 декабря; его открытые пункты перенесены сюда.

**Ждёт владельца**

1. Поставить 2.16.0 на панель и послушать: сигнал, громкость, щелчки, память, потом радио. `docs/53`.
2. Голос: выбрать голос и вписать на странице `/sound` адреса озвучки и распознавания. Домашний сервер речи пускает по списку адресов, туда нужно добавить панель.
3. Первый вопрос голосом через микрофон Sense: только после слова «готов».
4. Music Assistant: включить плеер панели и проверить с настоящим сервером.
5. Батарейка CR2032 на J4, `docs/49`. Опыт с Wi-Fi: пару дней отметок «Я ухожу» и «Я здесь», `docs/47`. Яркость ночных часов в тёмной спальне, `docs/50`.
6. Отправка на GitHub и релиз: по слову владельца.

**Дальше, по порядку**

| № | Что | Зачем |
|---|---|---|
| 8 | «Живое утро» с настоящим Claude: послушать и посмотреть, что получается, поправить задание | готовое дело есть, с настоящим Claude не пробовали, каждый запуск платный |
| 9 | Музыка сцен дня: Утро, День, Вечер, Ночь, Никого, Возвращение | таблица сцен в `docs/47` ждёт согласия |
| 11 | Самая сильная точка доступа | в 1 запуске из 7 берётся дальняя |
| 12 | Панель как сервер MCP | Claude на компьютере управляет ею напрямую |
| 13 | Музыка для осциллографа: стерео с панели на экран X-Y, общий объект «путь» | первый общий кусок для панели и NickoScope32 |
| 14 | Обложки альбомов через HA или Music Assistant | SlimProto их не передаёт |
| 15 | Подстройка хода часов по данным за неделю | `/api/info`, раздел `rtc` |

**Задачи плеера от агента** (список из прежнего разговора не найден, это предложение)

| Задача | Как сказать | Готово |
|---|---|---|
| Разбудить музыкой, если станция молчит, то сигналом | «буди по будням в 7:30 станцией Jazz» | да |
| Таймер сна: музыка затихает сама | «выключи музыку через 40 минут» | да |
| Записать передачу по времени | «запиши станцию завтра с 20:00 до 21:00» | да |
| Музыка по событию: закат, дождь, гость | «на закате включи папку evening» | да |
| Сочинить мелодию и играть её по утрам | «сочини утреннюю тему и буди ею» | да |
| Подобрать музыку под погоду и час | «поставь что-нибудь к дождю» | да, из избранных станций и медиатеки |
| Продолжить с того же места на другой колонке | | нет, через Music Assistant |
| Помнить, что понравилось | «запомни эту песню» | частично: память агента, без общего списка |

## Что пересмотрено из сделанного 26 декабря

| Где | Что было | Что стало |
|---|---|---|
| Страницы агента | пять подряд опускали внутреннюю память до 4,3 КБ | следующая ждёт, пока уйдут прежние (2.16.0); на панели ещё не измерено |
| Обновление по воздуху | пауза сети дольше 15 секунд перезапускала панель | паузу до 40 секунд терпит, дальше закрывает связь без перезапуска; проверено на твинсе с паузами 22 и 55 секунд |
| Микросхемы на плате | агент знал только о модулях Sense | панель опрашивает свою шину: `/api/info`, поле `i2c`, и список устройств агента |
| Копия настроек на карту | не было списка станций | есть |
| Будильник, таймер, напоминание | только экран и свет | звучат, а при настроенном голосе говорят |
| Источники API | переезд адреса (301, 302) показывается ошибкой | так и осталось: ключ не должен уйти на чужой адрес сам |
| Дела и коннекторы | проверены на твинсе, на панели за PIN не проверялись | проверить вместе с владельцем |
| Набор для ESP32-S31 | ни одна прошивка не собиралась | первая сборка, когда плата будет в руках |

## План работ, 2026-12-26 (заменён)

**Ждёт владельца**

1. Батарейка CR2032 на J4: до подключения посмотреть, что D5 и R2 пустые, проверить полярность. После: включение без сети, `docs/49`.
2. Опыт с Wi-Fi: пару дней отметок «Я ухожу» и «Я здесь», затем `tools/radio/report.py`, `docs/47`.
3. Яркость ночных часов в тёмной спальне, `docs/50`.

**Дальше, по порядку**

4. Панель сама опрашивает свою шину I2C и показывает найденное (SHTC3, ES7210, ES8311, PCF85063, QMI8658) рядом с модулями Sense; агент о них знает.
5. Выбор точки доступа: в 1 перезапуске из 7 всё ещё взята дальняя. Надёжно брать сильнейшую.
6. Подстройка хода часов: посмотреть `/api/info`, раздел `rtc`, через сутки и через неделю.
7. Сцены дня (Утро, День, Вечер, Ночь, Никого, Возвращение), `docs/47`: таблица ждёт согласия; «Никого» зависит от пункта 2. Ночь уже сделана.
8. Релиз 2.14: заметки, проверка веб-установки с новой разметкой, кнопка Update now должна брать и прошивку Sense. Публикация только по слову владельца.

**Агент, следующий этап** (решено 2026-12-26: агент развивается для панели и для NickoScope32)

- Сделано в 2.15.0: дела, источники API, коннекторы MCP, навыки, `docs/51`.
- Новые функции рисования для Lua по исследованию, `docs/52`, по отдаче: ровные тени при выводе кадра; `px.path`, `px.stroke`, `px.fill`; `px.stamp`; движение шума в `px.field`; `px.mask`; `px.big`. Цены расчётные, каждую мерить на панели.
- Панель как сервер MCP, чтобы Claude на компьютере управлял ею напрямую.
- Общий объект «путь» для панели и осциллографа. NickoScope32 не менять до отдельного слова.
- Живой разговор с панелью (GPT-Live), план в `docs/56`: сначала проба русского языка на Mac, рисует панель. Ничего не начато.
- Обновление по воздуху: сторож 15 секунд сработал при остановке сети во время загрузки (2026-12-26, 23:39). Сделать загрузку устойчивой к паузам.
- Страницы агента (по 15-22 КБ) уходят одним куском: пять подряд опустили внутреннюю память до 4,3 КБ (панель, 2.15.0; отказов не было). Отдавать порциями.

**Потом**

9. QMI8658: постукивание по корпусу, поворот картинки.
10. Выбор модели Claude по сложности вопроса (Haiku, Sonnet, Opus).
11. Драйверы частых датчиков I2C, ИК-передатчик, датчик присутствия LD2450.
12. HUB75 3.1.3 с кадром в PSRAM: освобождает около 170 КБ внутренней памяти, но при пробе была авария. Нужен длинный прогон.
13. Ответы на GitHub: mrcodetastic (обсуждение 962), esp32sim (issue 159). Отправлять только по слову владельца.
14. Общие модели лиц в отдельный раздел Sense, когда 0,5 МБ запаса станет мало, `docs/48`.

**Неясное**

- 2026-12-26 около 21:21 чистовая 2.13.0 после первой установки упала до подтверждения (причина 4), панель вернулась на прежнюю программу. Снимка памяти не осталось. Со второй установки та же сборка прошла семь перезапусков.
- Восстановление с копии: `~/panel-flash-2026-12-26` на Mac, порядок в `docs/48`.
