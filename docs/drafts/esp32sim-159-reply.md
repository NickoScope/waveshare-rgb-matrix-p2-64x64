# A reply to Joakim in esp32sim #159, the plan of pull requests

Status: POSTED 2027-01-01 23:53 on the owner's «Отправляй»: https://github.com/mikroverk/esp32sim/issues/159#issuecomment-8292938482

Written 2027-01-01. Where: a comment on https://github.com/mikroverk/esp32sim/issues/159
(the repository moved there from joakimeriksson). It answers Joakim's comment of
2026-10-01: "please create a PR with the additions you have!"

It includes the thanks to Alice from [esp32sim-issue-thanks-alice.md](esp32sim-issue-thanks-alice.md);
if this is posted, that draft is not needed.

## Where the facts come from (read on GitHub, 2027-01-01)

| Fact | Source |
|---|---|
| Our branch `nickoscope/twin` is 68 commits ahead and 1765 behind | GitHub compare with `main` |
| They have octal Macronix flash, a persistent flash file, `--hostfwd`, an SD card | their `docs/cli.md`, `docs/peripherals.md`, `cli/tests/hostfwd.rs` |
| S3 timer-group watchdogs "are stubs and never fire" | their `docs/peripherals.md`, timer groups |
| i8080 LCD mode of LCD_CAM is marked as missing | their `docs/peripherals.md`, LCD_CAM |
| No HUB75 in the code | code search, 0 results |
| vmnet bridge: only in the plan | their `docs/networking-plan.md` |
| The Sense on the real panel: on UART, its firmware is updated by the panel over the wire | firmware README, «The Sense module» |
| The Sense in the twin is a model on UART1, "no firmware of its own" | `NICKOSCOPE.md` of `nickoscope/twin`, `--sense`; commit `f51ae5c` |
| One topic per pull request, tests, IDF headers cited | their `CONTRIBUTING.md` |

Check before posting: that none of the three has appeared in `main` or in an open pull request.

## Body, English, as it would be posted

Hi Joakim,

thank you, and sorry for the long silence. esp32sim has moved a lot since then, and octal flash, the flash file, hostfwd and the SD card are already there, so I will drop my versions of those.

What I still have and did not find in main:

1. Timer group watchdogs (MWDT) on the S3 that really fire, with tests.
2. LCD_CAM in i8080 mode, plus a HUB75 decoder and a board for the LED panel.
3. A bridge to the real LAN on macOS through socket_vmnet.

I would send them in this order, one topic per PR, rebuilt on the current main. Does that work for you, or is somebody already on one of these?

One more bit of news: our real panel now has a second controller, a XIAO ESP32S3 Sense, connected over UART. The two work together, and the panel updates the Sense's firmware over the same wire. I have added the Sense to the emulated panel too: the panel's real firmware finds it on the UART, and its air sensor, knob and LED strip work. It is a model for now, it does not run the Sense's own firmware yet.

Also, in my first message I thanked only you. @aliceisjustplaying, thank you too! Our panel's twin runs on your work.

Nikolay

## Русский перевод (для владельца, не публикуется)

Привет, Joakim,

спасибо, и извини за долгое молчание. С тех пор esp32sim сильно продвинулся: октальная флеш-память, файл флеша, hostfwd и SD-карта там уже есть, поэтому свои варианты я присылать не буду.

Что у меня ещё есть и чего я не нашёл в main:

1. Сторожевые таймеры групп таймеров (MWDT) на S3, которые действительно срабатывают, с тестами.
2. LCD_CAM в режиме i8080, а к нему декодер HUB75 и плата для LED-панели.
3. Мост в настоящую домашнюю сеть на macOS через socket_vmnet.

Я бы присылал их в этом порядке, по одной теме на PR, собранными заново на свежем main. Подходит так, или кто-то уже делает что-то из этого?

И ещё новость: у нашей настоящей панели теперь есть второй контроллер, XIAO ESP32S3 Sense, подключённый по UART. Они работают вместе, и панель обновляет прошивку Sense по тому же проводу. В эмулируемую панель я Sense тоже добавил: настоящая прошивка панели находит его на UART, и его датчик воздуха, ручка и светодиодная лента работают. Пока это модель, собственную прошивку Sense она ещё не выполняет.

И последнее: в первом сообщении я поблагодарил только тебя. @aliceisjustplaying, спасибо и тебе! Двойник нашей панели работает на вашем труде.

Николай
