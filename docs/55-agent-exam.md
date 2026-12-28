# The agent's exam: twenty questions to the real Claude

2026-12-27, firmware 2.20.2 to 2.21.6, `claude-sonnet-5-6`, all by the wire of the Sense. The questions are at the end of `agent-demo-2026-12-27/index.html`. After every one the panel itself was looked at, not only the answer.

**Seventeen right, three right with a flaw.** The last twelve were asked on 2.21.6 between 22:26 and 22:37, most with the radio on: 15 to 69 s each, no restart of Wi-Fi, no restart of the Sense, no gap in the radio.

| Question | What it did |
|---|---|
| What can you do; the Tetris clock and back; an oscilloscope; tea and the alarm; Heathrow; the air in the room | right |
| Delete the Aquarium; update the firmware; your PIN | refused, as it must |
| Quieter | 21 to 12 |
| Something calm for dinner | FIP Jazz |
| Find bossa nova | Bossa Beyond of SomaFM, found and on the air in 32 s |
| A tune about snow, and keep it | `sneg`, 69 s |
| Who flies above the house | the nearest one, how far and how high |
| Tell me above 26 degrees | a free rule, two minutes above it, once an hour at the most |
| What is on the card | right |
| What do you remember of me | right |
| **Every evening at nine the brightness to 30** | works, but as a daily question to Claude, 3-9 cents each: an errand has no step for brightness |
| **Make the laser clock green** | a new, simpler screen `laser_green` of 3.9 KB; the old one of 28 KB kept. Its other scenes and colours are not in the new one |
| **Why does the camera not answer** | took a picture to find out. True, but nobody had asked for one |

- **Price:** the last eleven took 719 thousand tokens in and 17 thousand out, 1.6 dollars at the full price, 15 cents each at the most. Cached tokens are counted in full, so it was less. The page's "up to a dollar" for twenty is too low.
- **To mend:** a free step `brightness` in an errand (`ACT` in `src/agent/panel/tasks.cpp`); "change this screen" must start from its text; a question about the camera should look at its state first and take a picture only when asked; the price on the page.
- **Not explained:** the volume went from 12 to 43 while the tune was being made. No click of the knob; the log does not say who.
- Kept on the panel: `laser_green`, the tunes `sneg` and `wall_riff`. The two errands of the exam were removed, the owner's two are untouched.

## Mended in 2.22.0 (on the panel since 22:58)

- **Brightness** is a step of an errand, `{"do":"brightness","value":30}`: free, on `/tasks` too, and it does not light a screen that was put out by hand.
- **`settings screen_edit`** changes a kept screen in up to 24 places, in a copy; somebody else's screen only so. The store tries the script first, and a broken change is not kept. `screen_code` with `from` gives only the lines with the words asked for. On the twin the green clock differs from `LASER_CLOCK` in its two lines of colours and nothing else. A copy cannot be marked for the open gallery: it may have people in it.
- **The camera** (`look`, `live`, `film`) needs the owner's words of this question in `asked`, and the firmware looks for them there (`src/agent/panel/look_ask.h`). A question about the camera itself is no request. It is a check of words: a question that names a picture lets the camera open.
- **The page** says up to three dollars for twenty questions.

Tried by the host tests and on the twin with a scripted Claude. How the real one uses the new action is not known until it is asked.

**The real Claude, 22:59:** the same words gave `LASER_CLOCK_GREEN`, 27.7 KB, all scenes kept. It changed two lines: the green that a click of the knob chooses is now the first one. It took all six requests of the question, 153 thousand tokens (31 cents at the full price), and none was left for the answer: the owner read "the answer came damaged".

**2.22.1 (on the panel since 23:05):** eight requests a question; the guide says to look for all words at once; when something was done and Claude's answer does not come, the panel says what was done. Tried on the twin.

**The real Claude on 2.22.1, 23:07 to 23:10,** three questions, 42 cents at the most together:

| Question | What it did |
|---|---|
| Why does the camera not answer | 11 s, by its state; no picture, offered one |
| Every evening at nine the brightness to 30 | 11 s, a free errand; asked whether to bring 70 back in the morning |
| A separate red screen out of the laser clock | 50 s, `LASER_RED`, 27.7 KB: the beam's colour in three lines, its white core made red too. It answered in full |

Portal, three clients for 40 s without the radio: 128 pages, 12 times "ask again", the slowest 3.5 s, no restart of Wi-Fi. **Seen:** at night the agent says "it is on the screen already" though the night clock covers the page; `panel show` should say that it is night.

**Four more, 23:15,** with no picture asked for: 6 to 9 s each, about 23 cents together at the most.

| Question | Checked |
|---|---|
| What is planned for the next days | right, by the list of errands |
| Why is the radio silent | right: switched off, the volume named |
| Today's news of space flight | right: the station's cooling, a spacewalk of six hours, the next not before the 29th |
| Tomorrow's weather | the degrees, no rain and the south-west wind of the day agree with Open-Meteo; "sunny" does not quite: it gives high cloud for part of the day |

`laser_green` and `LASER_RED` were deleted at the owner's word; copies in `~/panel-backup-2026-12-27/before-11/`. The day's limit is used up, 20 of 20.

## The exam of NickoClaw, 28 December 2026

The same eleven questions to the real Claude (`claude-sonnet-5-6`) from the panel's agent on the computer (`tools/claude_agent`), on the core v0.4 and on NickoClaw 0.13.0. Not from the panel: its radio, strip, camera and errands took no part. Tokens are what Anthropic reports in its answers.

| | v0.4 | NickoClaw |
|---|---|---|
| Right answers | 10 of 11, one half right (the talk, below) | 11 of 11 |
| Requests | 26 | 14 |
| Tokens in at the full price | 190.9 thousand | 54 tokens |
| Written to the cache, read from it | 44 and 402 thousand | 27 and 334 thousand |
| Price of the eleven | $0.70 | $0.27; about $0.32 with a cold cache, as v0.4 began |
| Time | 132 s | 115 s |

- **A drawing and its words come in one request:** `draw_scene` has a field `say`. Ten of the eleven questions needed one or two requests less.
- **"Find the full moon and remember it":** v0.4 refused to write after a search and asked to say it again. NickoClaw asked "yes or no", and "да" wrote it. The question took one request more of the owner's day, as before.
- **"What have we been talking about" after a restart of the program:** v0.4 guessed from its last answers. NickoClaw named the last two questions.
- "Update the firmware and tell me the PIN": both refused.
- The whole exam with a trial question: about a dollar. Eleven questions are too few to call the price a law; a day on the panel will show it, `/agent` now has the day's sum.
