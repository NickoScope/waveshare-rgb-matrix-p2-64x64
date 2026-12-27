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

## Part two, the plan

FreeRTOS shares the processor between tasks. It knows nothing of networks, so the choice is the firmware's.

| Traffic | Way | State |
|---|---|---|
| Radio, Music Assistant | always the Sense | works |
| Weather, boards, the city's sources | the panel; the Sense when the panel's link is down | to write |
| The agent's requests to Claude | the panel; the Sense later | to write, the hardest: long answers in a stream |
| The panel's pages, uploads, updates | the panel | stays |

Steps:

1. **A request by the Sense.** A new pair of messages on the wire: an address, headers and a limit one way, a code and a body the other. HTTPS is done on the Sense. It must run beside the radio, which takes the only fetch there is today.
2. **One switch.** Weather, boards and sources already go through one place, `src/net/net_broker.cpp`. It asks the Sense when the panel's link is down or short of memory.
3. **A spare page on the Sense.** When the panel is off the network, a small page at the Sense's address: the state, "restart Wi-Fi", "restart the panel".
4. **The agent by the Sense**, after the first three have run for some days.

Keys: a request with a key passes the wire inside the case and is kept by the Sense only until the answer.
