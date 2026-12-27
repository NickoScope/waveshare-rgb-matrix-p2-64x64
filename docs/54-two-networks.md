# Two networks: the panel's Wi-Fi and the Sense's

27 December 2026. Part one is done in firmware 2.20.2. Part two is a plan, nothing of it is written yet.

## What happened

At 16:15 the panel (2.20.1) left the network for about three minutes. The picture and the radio went on: the radio comes by the Sense's Wi-Fi and the wire.

| Fact | Value |
|---|---|
| Signal afterwards | -58 dBm, the aerial is not the cause |
| Memory for Wi-Fi at rest | 14.8 to 17 KB |
| Memory for Wi-Fi at the worst | 1,256 B, later the same day 696 B |
| Refusals of memory to Wi-Fi | 12 before, 95 half a minute later |
| Last refusal, then the restart of Wi-Fi | 16:15:26, 16:18:32 |
| Back on the network | 4 s after the restart |

The load at that moment: the agent's page with its album, and a copy of the uploaded screens, one after another, taken by the assistant. After the refusals the board still received and could send nothing. The watchdog counted what came in as a sign of life.

## Part one, 2.20.2

- After a refusal of memory only the router's answer to the panel's own ping counts. Three silent rounds restart Wi-Fi. On the twin, with a made-up fault and requests coming in all the time: about 10 s.
- The first restart is no longer forbidden in the first minute after a start.
- No access point for 90 s: Wi-Fi is restarted whole, not only asked to reconnect. The panel itself is not restarted for that.
- Long answers wait, up to a second a piece, while Wi-Fi has less than 6 KB. The source of a screen and the album's pictures are refused with "ask again" when memory is short.

Not proven on the twin: the return to the network after the restart. The emulator does not rejoin. The same restart code brought the real panel back at 16:18:36.

## After 2.20.2

2.20.2 made it worse: a ping needed a task with 3 KB of stack, it could not be made while the agent talked to Claude, and that was counted as silence. Seven restarts in half an hour. 2.20.3 pings from loop() by a socket and never counts a question it could not ask. The same load on the panel, the screens copied while the radio plays: at the least 2,960 B free (it was 972), 25 refusals in the first 40 s (it was 118 in all), one real loss of the link, back after about 20 s.

What eats the memory: packets on their way out, 190 B more than what they carry, 1,626 and 1,214 B, the very sizes that were refused. A page keeps two on their way now.

## Part two, 2.21.0 and the Sense 0.12.0

Tried on a twin, then on the panel.

- **The pipe** (`src/link/pipe.cpp`, `xiao/src/pipe.cpp`): the Sense opens a TCP connection and carries its bytes both ways over the wire. The panel connects to itself, 127.0.0.1, and the near end of the pipe is there. So the TLS and the check of the certificate stay on the panel. The Sense sees the server's name and closed bytes.
- **Who uses it:** every `TlsClient`: the agent, the weather, the boards, the links. First the panel's own Wi-Fi, then the Sense; at once the Sense when the panel's link is down.
- **The Sense stays on Wi-Fi** (`xiao/src/home.cpp`), from the first word of the panel, not only for the radio.
- **On the twin:** a question to a stand-in for Claude, 2.2 s by its own Wi-Fi, 6.4 s by a stand-in for the Sense. A real server with its real certificate through a wire losing 3 % of the frames: 200, the right answer.

**On the panel, 27 December, 17:52 to 18:15 (2.21.0).** Five questions to the real Claude, all answered right, the radio without a gap. During the third the panel's own Wi-Fi stopped and was restarted; a connection by the Sense was opened and the answer came. Three weak places, mended in 2.21.1 and the Sense 0.12.1, installed at 18:24:

- Every question of 80 KB by the panel's Wi-Fi costs dozens of refusals of memory. The agent goes by the Sense first now, by the panel's Wi-Fi if that fails. Both ways tried on the twin.
- After a restart of Wi-Fi the portal answered 503 for ever: 13.4 KB free, the largest piece 4.6 KB, 7.4 KB in one piece asked for. Only one packet has to be in one piece now.
- The camera started four minutes after the Sense, and the wire broke twice meanwhile. Each try to start it holds loop(). One try each half a minute now, not three. The ribbon is still to be looked at.

**2.21.1 and the Sense 0.12.1 on the panel, 18:24.** One question to the real Claude, four requests, all four by the Sense: 4 refusals of memory at the panel's Wi-Fi, no restart of it, the radio without a gap, 27 s in all. The wire stays at 3 Mbit/s while the camera does not start; at 200 s it had not started yet.

Left: a small page on the Sense for when the panel is off the network; the panel's own pages do not open by it.

## The evening of 27 December: hangs of 2.21.1

| Start | Reset reason | What was going on |
|---|---|---|
| 18:57 | 5, interrupt watchdog | 20 s after an answer that took too long |
| 19:28 | 5 | nobody asked anything |
| 19:31 | 5 | two minutes after a start, 24 KB free, the page CALENDAR, the carousel on |
| 19:43 | 4, a crash with a record | 18 s after an answer of the agent |

The record of 19:43: `malloc()` stopped in an assert, its list of free pieces was spoiled. A spoiled list can also make it go round for ever with the interrupts off, which is what reason 5 looks like. So the heap is being spoiled, and it is not known by what.

Looked at and found clean: every one of the 29 screens on a Mac with bounds checked (`fxhost` with the address sanitizer, 150 frames each); the library's secure client on a twin with dirty memory and a silent server. Not looked at yet: the end of the agent's scene, the change of a page, the loopback connection of the pipe on the real board.

2.21.2 has a black box (`src/health/black_box.cpp`): after a hang the journal has a line `[hang]` with each core's last task and the last four addresses. Decode them with that version's `.elf`.

Also that evening: the panel's Wi-Fi stopped at 18:43, 18:54, 18:56, 19:02 and 19:19. The rail and flight boards were fetched by it, not by the Sense. And the home's internet itself had bad minutes about 19:27, seen from a Mac too.

## The root of the losses, 2.21.3

arduino-esp32 2.0.17 starts Wi-Fi with up to 32 buffers for sending and 32 for receiving, 1.6 KB each, taken from the internal memory when wanted (`WiFiGeneric.cpp:674`). The panel has some 15 KB left. When one for sending is refused, nothing leaves the board until Wi-Fi is started anew. Under 2.21.2 with the presence experiment off, on 27 December: 20:37, 116 s; 20:42, 22 s and 67 s; each about when a page was opened or a question asked.

2.21.3 takes four buffers for sending once, at the start, and allows eight for receiving (`src/network/wifi_buffers.cpp`, the linker's `--wrap`). Cost: about 8 KB of internal memory for ever. On a twin six clients at once for 45 s: 126 of 126 answered, no refusal.

Two more reasons for a portal that does not answer, both mended there: pages sent into a dead link held `loop()` for 10 to 14 s each and kept the watchdog from its pings; and the portal shut itself while the agent was thinking.

Not explained by this: the spoiled heap and the hangs of 2.21.1. None since 2.21.2 so far.

**2.21.3 on the panel, 20:55.** With the radio playing, six clients at once for 45 s: 47 answers, 2 times "ask again", no refusal of memory and no restart of Wi-Fi. A page alone: 0.2 to 1.2 s. But the agent could not answer: 7 KB were left with the radio on, its TLS took them down to 284 B.

**2.21.4, built, tried on a twin only.** The panel no longer connects to itself: `TlsClient` does the handshake itself and its bytes go into the pipe's rings (`pipeSend`, `pipeRecv`). A real server by a wire losing 3 % of the frames: 6 to 7 s, it was 10 to 16. Certificates: the right one taken; a wrong host, a self-signed one, an unknown root refused, by the Sense and by the panel's own Wi-Fi.

**21:19, 2.21.3 stood still until the owner switched it off at 21:30.** Two uploads of 2.21.4 had just been broken off by the assistant's own script. The picture stood, no ping was answered, the journal has no line about Wi-Fi. The likely reason: 2.21.3 allowed eight buffers for receiving, and what a socket has not read lies in them; two abandoned uploads can hold them all. Not proven, the black box is lost with the power.

**2.21.5, built, tried on a twin only.** Receiving has its 32 back. Wi-Fi is stopped and started instead of unloaded, so it need not find 13 KB again; if it does not start, the panel restarts. An upload whose sender has vanished is given up after 25 s. On the twin: back on the network 23 s after a made-up fault, the first time the emulator came back at all; three uploads broken off, then 121 requests of 121 answered.

**2.21.5 on the panel, 21:54, by USB.** Twice it would not go by the network: 2.21.3 with its eight buffers for receiving took under 1 KB/s. Written to `app1` only, the hash verified, 29 s; settings and 30 screens kept.

| What, with the radio on | Result |
|---|---|
| The question 2.21.3 failed on | answered in 27 s, by the Sense, no refusal of memory |
| A hard rock piece | about a minute, played and kept |
| Three clients at once, 40 s, no agent | 42 pages, 20 times "ask again", no restart of Wi-Fi |
| Four clients and a question together | the Sense restarted at 21:59, the agent answered "no connection" after 83 s, one page took 33 s, 320 B of memory at the least |

No restart of the panel's Wi-Fi in any of them. Open: why the Sense restarted. It says its reset reason in the live log only, which was off; it is on since 22:00 for that (`/api/log?on=0` puts it back). To do: that line into the journal on the card; a look at the pipe's 6 KB stack on the Sense.

**The camera, 22:02 to 22:09.** It was found (`OV3660`) but gave nothing: no live picture, no photo, no word of a failure, and the Sense's PSRAM did not move, so its frame buffers were never made. The same with the radio off. The camera's task on the Sense stood still, everything else there worked; where it stood is not known. The owner took the power off and looked at the ribbon: found within 31 s, 226 pictures at 11 a second, none lost. Two things changed at once, so which one helped is open. To do on the Sense: a watch over that task, that says where it stands and starts the Sense anew.

**2.21.6 and the Sense 0.12.3, 22:16, built, not on the panel yet.** The watch: the camera's task says what it begins and for how long at the most (15 s for a picture, 40 s for a start, 2 minutes and more for a film). When it is late, up to seven places in the code where it stands are kept in memory that outlives a restart, the Sense starts anew, and the panel puts the line `[xiao] camera: stood ...` in the journal. After three restarts without a good picture the camera is given up. The reset reason of the Sense goes into the journal too, so 21:59 will not be a riddle again.

- Read the places: `xtensa-esp32s3-elf-addr2line -pfiaC -e agent-firmware-2026-12-25/sense-0.12.3.elf ADDRESSES`.
- Try it on the panel: POST `/api/sense` `{"stand":true}` with the PIN; in 15 to 20 s the Sense restarts by itself.
- Not covered: the camera's first start after the power, which is in `loop()`.
- Tried so far: the decision on a computer (26 checks); the panel's part starts on the twin. The restart and the places themselves only the real Sense can show.

**2.21.6 on the panel, 22:18, by the network: 5.5 MB in 64 s** (2.21.3 took 0.7 MB in 237 s and broke off). The Sense had 0.12.3 by 22:20, settings kept. The trial on the real Sense: its camera's task stopped on purpose, the restart after 15 s, the camera there again 3 s later. The journal has `camera: stood 15 s at a trial, 42016f51 4200370d`: `delay` called from `work` in `camera.cpp`, the very place. The system's own `vTaskDelay` was not in the list, so the innermost place may be missing. Not seen yet: a real standstill, and the giving up after three restarts. The lines come twice while the live log is on.
