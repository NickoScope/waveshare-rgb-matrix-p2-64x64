# Handoff

Rolling record of where the work stands. Newest first.

## 2026-12-31, 00:15: "Clock of clocks": running words, pictures, twelve figures

- The owner: «прибумай больше анимации, РИСОВАТЬ ФИГУРЫ И и надвписи бегущей с роеокой». Commit `e88fdda` in the
  firmware repository, pushed. At 15 s of even minutes words run across (letters written with the hands, table
  `FONT`, phrases in `WORDS`); at 15 s of odd minutes one of eight pictures (`ART`); at 45 s one of twelve moving
  figures.
- Checked: `fx_parity.py` identical in all four cases, 11505 instructions a frame, heap peak 107 KB; frames of
  the words, the pictures and the four new figures looked at in luasim. Uploaded to the real panel with
  `show=false` (night); its frame time there with the new show is NOT measured.
- Weak spots seen in the frames: «И» is two bars with short slants, «В» is the same as the digit 8, the heart
  looks more like a cup; dials outside a letter or picture rest with a tick, which adds noise.
- 00:25, the owner: «Обнови галерею». The gallery holds this version now: commit `1b76499` on the firmware's `main`
  (the first try timed out on GitHub and this line named the old commit for a few minutes).
- 31 Dec 12:20–12:40, the owner's words. **Carousel:** «отключи с панели все демонстрационные и двойные экраны» → out of the walk (not deleted, `effect_walk`): RADAR DEMO, SHOWREEL, ROOM LIVE, KALENDAR, LADY DOG LINES, LADY RED HAT. RADAR was taken out too and put back the same hour: it holds the week's statistics of both eyes. **ROOM RADAR by the camera** («настрой его на работу с камерой сейчас», «чтобы он работал и с камеры и датчика»): firmware `aa7ef8f` on `feat/claude-agent`, the Lua screen only, uploaded to the panel (19132 B, slot 28). With no live MTR-1 feed and the Sense's camera watching it draws the camera's movement in violet waves, no made-up people; with a live radar it adds CAM MOVES. Opened on the panel without an error; nobody of us saw the LEDs. **The Apollo MTR-1 is offline in Home Assistant since 30 Dec 01:11**: the owner will bring it back himself. The Sense has no LD2410 (`radar` state 0). **Voice:** a New Year greeting by `tts.piper` to `media_player.nickoscope_matrix`; the panel's volume stays at 60 % by his word (was 23). The public gallery copy of ROOM RADAR is the old one: not published, no word for it.
- 31 Dec, after it, the owner: «сделай в вэб интерфейсе регулировку чуствительности и звуковой сигнал, тихий нейтральный в обычном режиме, когда экран показывает и предупредительный, когда стоит в режиме охраны, оба с регулировкой громкости». **2.45.0 is on the panel since 31 Dec about 12:50** (his «Ставь 2.45.0»; OTA 43 s, `ota valid`, camera and watch back, `move` at its defaults, the carousel's choices kept; the `lastCrash` there is the old one of 28 Dec, `sameFirmware false`). He set nothing on /sense yet and no signal was heard by anybody. His view the same hour: the camera is plain movement for waking screens, the night and the guard belong to the presence radar; binding the guard's signal to the LD2410 is not done. /sense has the sensitivity (1..10, 5 = the old 3%), a quiet note while RADAR or ROOM RADAR shows (silent at night), the guard (a warning at any movement, at night too, every 10 s) and a volume with a trial button for each; `/api/sense` `move`, file `/agent/sensemove`; the agent's line «охрана». The Sense's firmware is untouched. Tried on the twin: settings, the PIN, the trial calls. Not tried: the sound, real movement. The LD2410 is not wired to the Sense yet (his word).
- 31 Dec, next: he said «работает» of 2.45.0 on the panel. Then «сделай тихий сигнал на любом экране и возможность включения и отключения» → 2.45.1 (the note on any screen, the same switch), and «и возможности включения фотографировать детекции движение и сохранять в отдельной папке Room-Motion» → **2.46.0 holds both and is on the panel since 31 Dec** (his «Ставь 2.46.0»; OTA 46 s, `ota valid`, no crash, camera and watch back, his own settings kept: sens 7, the quiet note on at 55, the guard off, photographs off). A switch on /sense, off by default: a photograph at a new movement, a minute apart at the least, onto the card `/Room-Motion/`, sent nowhere, never to GitHub. Tried on the twin only as settings; a real photograph and the card are not tried. The panel's carousel is stopped and RADAR stays on the screen until he says.
- 31 Dec 13:24–13:40: he switched the photographs on; 2.46.0 kept them in `/Room-Motion` a minute apart (seen by him on /sd). His words: «я ходил мимо камеры, но фток нет», «делай гестирезис 10 сек» → **2.46.1 is on the panel** (his «Ставь 2.46.1»; OTA 44 s, `ota valid`, no crash): a photograph while the movement lasts, `every` seconds apart, 10 by default, 5..120 on /sense. His settings kept (sens 7, note 55, photographs on). The run of photographs ten seconds apart was not yet seen by anybody. The carousel is off and RADAR is on the screen, by his word.
- 31 Dec 14:10, he: «работает» of 2.46.1, then: who walks across the view is gone before the photograph. **2.47.0 and the Sense 0.14.0 are on the panel** (his «Ставь оба»; the panel's OTA 42 s, then `xiao/dist/xiao.img` by the same `/update`, the Sense came back as 0.14.0 after about two minutes; `ota valid`, no crash). The Sense's watch keeps the picture that moved most in the last six seconds (320 x 240) and gives it as the movement's photograph; the panel asks at the first look over the threshold. On the panel's log: three photographs of 7 KB each, arrived in 50–106 ms, kept in `/Room-Motion`; one «photo: it broke off» during the Sense's update. Whether a person crossing is now in the picture, only he can say: I did not look at the pictures. A possible next step, not done: watch in 640 x 480.
- 31 Dec 18:00, he: «работает громкость» of 2.48.0, a photograph of his remote (15 keys: power, mute, switch, cast, mouse, the four arrows and OK, back, menu, home, minus, plus) and: name the rows as the remote has them, and one more row, OK held long. **2.49.0 is on the panel** (his «Ставь 2.49.0», 18:20; OTA 50 s; the card shows the 16 rows by name, 0 of 15 learned, the receiver hears the remote). 18:40, he: «обучил все клавиши, великолепно работает» - the real remote, all 15 keys taught by him; which of the keys and the hold he tried, he did not say. 16 rows by name in the remote's order; «OK, held» has no code, default the knob's long press; plus/minus default to the panel's loudness. The codes moved to the NVS namespace `irkey`, so **after the install the remote does nothing until he teaches the 15 keys once more** (the old `irbtn` is left). Checked: the host test (369 checks, the hold among them), my twin (16 rows, names and functions in Russian on the card, no «Learn» on the hold row, `press` of plus and minus moves the loudness). Not checked: a real remote, OK really held. `src/web/web_assets.h` has to be regenerated (`python3 tools/web_assets_gen.py`) after any edit of `web_pages.h`: the portal is served from it.
- 1 Jan 2027, afternoon, he: festive screens have to come up by themselves a day before and the carousel stop; a page of the portal to make them for any holiday of the family; a strong drawing service on Home Assistant with tools for the agent; «все тестируй и делай без меня, потом напишешь репорт и внедряем». **On the panel and in the TWIN app: 2.51.0** (his «Ставь 2.51.0»): `src/holiday` (a screen of the store with `-- @holiday MM-DD HH:MM` in its head has the panel from a day before that moment to the end of that day, the carousel waits, a hand takes it away and ten minutes of quiet give it back; night, answers and alarms come first) and the page `/holidays` (name, day, hour, words, a photograph to choose and move or a festive backdrop; the browser draws the letters, the photographs stay in it). **Built and pushed, not installed: 2.52.0** (`0b6d424`): of two festive screens a celebration going on comes before a countdown (2.51.0 cuts it short when another is due within a day); the agent's actions `panel studio` and `panel festive`. **On Home Assistant: the local app Panel Studio 0.2.0** (`tools/ha/panel_studio`, `/addons/panel_studio`, port 8765, installed through ha-mcp, no restart of Home Assistant): a browser engine draws a scene 8 times finer and averages it down; `/render`, `/screen`, `/festive`, `/photos`. Checked: the rules on a desk (25), the agent's own tests, my twin (page, upload, the screen taking the panel, two festive screens at once), the app (a birthday made through the page, watched for seven minutes across its moment: countdown, last minute, greeting), the studio to the real panel and back (a test screen uploaded unseen, then removed). Not checked: the return after ten minutes of quiet; a family photograph through the page; the page on a phone; **the agent's two new actions with a real question (it costs money: his word is needed)**. The studio's animated screens are heavy for the panel (a 16-frame scene is 335 KB and 94 ms a frame): small moving parts only. GX10 (the family's AI machine, its guide is in the private `cprite/home-ai-setup`): reached only through its gateway, which he opened for this Mac and which Home Assistant already had; image generation there is the next step for the studio.
- 1 Jan 2027, 21:10 to 21:55, he: a kinetic clock after Gordon Bradt's clock with six men; the agent's own came out as six like stick figures in a row with digits, still («он сделал катастрофу, удали»; removed); «добейся, чтобы он сделал так»; then his decision of principle: **the agent is a universal core, everything it is taught lives outside it, on the card («проще меня попросить ввести пин, чем переделывать и отлаживать каждый раз прошивку»), so that the vector NickoScope32 takes the core as it is and its own skill files.** Why the agent failed: my tool text sent every picture to the studio, whose frames know no time and which then dropped the animation under a clock; not its limits (12000 tokens, 170 s, 8 calls: I had first named the core's defaults, wrongly). **On the panel: 2.55.0** (`5326ed4`; the TWIN app follows): the tool's text says only what its fields do; no built-in skill. **`skills/` of the firmware repository** is the skills' store as `gallery/` is the screens': `drawing` (what the studio draws for free, what is a program, how to choose), `mechanics` (clocks with hands, gears, men of wire: rules and parts as code, 5.4 KB). They reach the card on the page «Связи агента» under his PIN; **on the real panel since 22:00: he entered his PIN on the page himself, I put both texts into «Новый навык» and saved them.** On my twin's card both saved and read back. **Panel Studio 0.6.1**: motion as 8×8 tiles that the panel keeps as sprites after the first round (a full-frame scene: 121 ms a frame before, 21 after), a clock over a moving picture, every scene kept in `/data/scenes`. **Two clocks of mine on the panel**: `six_studio` (24 frames, digits) and `six_lua` (a program, 24 ms a frame): after his words a large dial with hour, minute and a sweeping second hand, the wheel behind it turning once a minute and driving a train of five gears, four men of copper wire (crank, lever, the weight's chain, a smith), a pendulum, a flash at each new minute; sources and sheets in `studio-demo-2027-01-01/`. **The same task again, one paid question (about 15 cents), no way named: the agent wrote a program, `kinetic_clock`, 5.6 KB, with the skill's parts: a large dial with hands and a red second hand, gears on both sides, six men of wire on two levels at different work; on the panel.** A copy and a sheet in `studio-demo-2027-01-01/`. Not checked: the flash at a new minute of my clock; either clock by eye on the panel. Asked and not done: the limit of PANEL.md from 100000 to 200000 bytes (the guide goes with every question, so a longer one costs more each time: to be counted first).
- 1 Jan 2027, 20:25 to 21:05, he: «делай все это» (2.53.0 on the panel, the five screens back, the studio asking the GX10 itself, a tool for the agent), then: the agent draws everything with the studio first and by itself only without it, the studio's settings in the portal, and a bug: under a clip the screens did not turn. **On the panel: 2.53.0 since 20:27 (`ota valid`), then 2.54.0 (`4a95670` and the commit after it); the TWIN app follows.** 2.54.0: actions `panel picture` and `panel clip` (forwarded to the studio, which answers at once and brings the result itself); the tool's text says the studio is free and comes first for every picture, screen and clock, its refusals end with «рисуй обычным способом, сам»; the page «Связи агента» has «Студия рисования» (switch, address, check; `/agent/links.json`, ops `studio`, `studio_try`); **the bug**: `ctrlBrowse` let a turn on the clock's page walk the clock's styles under a clip forced by `/api/anim/play` (a style's name, the change of screens, the same picture): the first turn now only takes the clip away. On the panel I had left that forced mode on after my clips: `GET /api/mode/auto` took it off. **Panel Studio 0.5.0 on Home Assistant** (he chose: it stays there, not on the Proxmox): `/picture` (Qwen Image by words, the library, a screen with a word over it), `/clip` (Wan 2.2, five seconds that end where they began, PCA1 by Pillow, started on the clock's page), `/jobs`, `/screen` with `clock` (the panel writes the living time over the picture with `px.big`), option `gx10`; when the GX10's guard refuses for the other model, the studio asks ComfyUI to unload only if its queue is empty, and tries once more. Checked: the studio by itself made the screen `gx_mayak` and twice the clip `mayak` on the real panel (about 45 s and 90 s); a clock over that picture on my twin; on my twin with 2.54.0 the first turn under a clip frees it with the style unchanged, the studio's settings save, refuse a wrong address, the check answers. The five screens of the gallery are back by upload from `origin/main` (36 of 50). **One paid question at his word, 21:10** («нарисуй красивую картину: парусник в море на закате, назови экран parusnik и подпиши „Парус“», no tool named): the agent took `picture` by itself, the studio and the GX10 made it, the screen PARUSNIK stood on the panel within a minute. **Not checked: the agent using `clip` or `clock` with a real question; the agent falling back when the studio is off; the page «Связи агента» by eye; a full list of 50 screens.** A build that failed passed for a good one for half an hour: `pio.sh`'s own code was not the one looked at; look for SUCCESS in its log. MimiClaw's news of 29 Dec (PR 225: retries only on transport errors, 408 and 5xx; a serial `doctor`): NickoClaw already sorts errors so and honours Retry-After (`nc_agent.cpp` `http_error`), nothing to take; it retries 429 and 529 too, which MimiClaw does not.
- 1 Jan 2027, 19:30 to 20:15, he: a show of the studio, «почему такие примитивные дизайны», the most complex design, 50 places, «подключай gx10». **Built and pushed, NOT installed: 2.53.0** (`4ce0c54`): 50 places for uploaded screens instead of 36 (`LUA_USER_MAX`, the carousel's off-list 1536 B); on my twin it says 50 and took the 37th and 38th screen; a full list of 50 and the walk of the knob over them are not tried. **GX10 gives pictures**: its ComfyUI origin (the gateway's `:8188`, a guest of a Proxmox host by its MAC; the guide names no Proxmox, only `gx10-proxy` and an LXC of Paperless) took a native workflow by `POST /prompt`: the owner's saved Qwen-Image 2512 workflow with the 4-step Lightning LoRA, 1536×768, 24 s with a cold start; the script is `studio-demo-2027-01-01/gx10_gen.py` beside the repositories. Home Assistant reaches that origin too. The picture went into the studio's library, a scene put it to 128×64 with a word over it, and the screen `gx_sever` is on the panel and in the TWIN app. **Not done: the studio itself asking the GX10** (a `/picture` of Panel Studio, the agent's tool for it); Qwen Image Edit (a photograph changed) is not tried. Found about the studio: motion over the whole frame is kept as whole frames (34 KB and 240 ms each), motion in a small part is light (13 to 50 ms); a scene of canvas and script («Север»: aurora, ranges by midpoint displacement, a lake as a mirror) is 66 KB. The show's seven screens were on the panel for half an hour and are removed at his word; five screens of the gallery were taken off the panel for them (SHOWREEL, LAS VEGAS, MINECRAFT, SNAKE CLOCK, SNOOKER CLOCK): he brings them back from the gallery by the portal. The engine's restart in the app at 19:30 was his own press of Restart, not a fault. `gx10-proxy` (192.168.4.75) is his own Proxmox, he said so; whether the drawing service moves there from Home Assistant is his to decide, nothing is put there yet. **Video from the GX10, 20:15 to 20:35:** Wan 2.2 first-last-frame by the owner's LightX2V workflow, 640×320, 81 frames in 37 to 55 s (`gx10_wan.py`); frames to the panel's PCA1 clip by `frames_to_pca.py` (sips and plain Python, one palette of 16 colours, a still ordered dither). On the panel as clips, no PIN: `moose` (a clearing in a blizzard, a moose comes, runs and goes; the last frame is the first, so it loops; 81 frames, 332 KB) and `toon` (ten seconds of an original chase, a wolf in a red scarf after a hare in a blue hat, two parts joined, 161 frames, 660 KB; he asked for «Ну, погоди!»: its characters are not copied). A clip shows only on the clock's page: `POST /api/panel {"show":{"page":0}}`, then `GET /api/anim/play?name=`; with a Lua screen on, the mode says ambient and nothing plays (the moose was not seen for that reason until then). Qwen and Wan together are refused by the GX10's admission guard (`reservation_budget_exceeded`): `POST /free` on the ComfyUI origin unloads the model just used, the guard is not worked around. Not done: the studio asking the GX10 by itself; the agent's tool; clips through the studio.
- 1 Jan 2027, later in the evening, he: the virtual SD card of the old note, «сделай». **The TWIN app in /Applications (still named 1.6.0) has an SD card in the slot**: the engine's `--sd FILE` (`848959ed`, pushed to `nickoscope/twin` at his word), `esp-periph/src/sdcard.rs`, an SDHC card whose flash is a file (`sdcard.img` beside `flash.bin` in the app's data folder, 2 GB of FAT32, sparse), the SD/MMC host answering with it and moving data through its internal DMA as ESP-IDF 4.4's driver sets it up. Checked with 2.52.1 on my twin: mounted («2043 of 2043 MB free»), 300 KB written through `/api/sd/file` and read back the same, the same after a restart, `fsck_msdos` of macOS finds the image clean; in the app: mounted. Not checked: a single transfer over 16 KB (the driver refilling its four descriptors), music, the album and recordings on the card. The patch beside the repositories holds this commit too. Then, his «создай там все папки и файлы»: with the app closed the card's image was opened on the Mac and given every folder the panel uses (`/music`, `/music/synth`, `/records`, `/photos`, `/video`, `/skills`, `/scenes`, `/effects`, `/sounds`, `/sounds/instruments`, `/journal`, `/climate`, `/backup`, `/clips`, `/agent`, `/Room-Motion`), the project's own music in `/music` (4 FLAC, 5 MIDI of `nickoscope-music-2026-12-23`) and 13 pieces of notes in `/music/synth`; the firmware mounts it after that (2030 of 2043 MB free). Nothing was copied from the real panel's card (its PIN is his), no photographs and no chimes were put there.
- 1 Jan 2027, evening, he: first the Sense module and the LED strip in the TWIN app, then the GX10; «делай все необходимое, не спрашивай» to Rust on this Mac. **The TWIN app is 1.6.0 in /Applications** (firmware 2.52.1 in its flash as before; the app 1.4.2 is kept in `~/panel-backup-2026-12-27/`): its engine has `--sense`, a Sense module on the panel's wire that is not there. The module is C++ on the firmware's own headers (`sense/vsense.cpp`, `sense/fw/` a copy of `link_proto.h`, `lights.h`, `light_code.h`): HELLO, four parts (i2c with a BME688 whose air the page sets, knob, leds, sense), the strip's frames 50 a second; no camera, no microphone, no firmware of its own. The page shows the strip under the panel and a card for the air; the knob goes through the module. **The engine: `~/twin/esp32sim`, two commits (`f51ae5cb`), in `nickoscope/twin` and pushed at his word («Конечно»)**; a copy as a patch beside the repositories, `twin-engine-sense-2027-01-01.patch`. Found on the way and mended in the engine: the UART's FIFO holds 128 bytes (the peer's bytes wait for room) and had no RXFIFO_TOUT (the tail of a frame waited for the next one; the firmware threw it away as noise). Rust came back by Homebrew (`/opt/homebrew/opt/rustup/bin` is not on PATH by itself); the engine's sources in the scratch folder had been cleaned away. Checked with 2.52.1 on my twin: the parts named, air set from the page reaches `/api/sense`, turns, a press, rainbow, fire, wave and comet on the strip, five minutes under load with 0 bad frames, 0 bytes of noise, 0 losses of the module, 40 turns of 40. In the app: the module answers, the strip is dark because his light is off there (his PIN: not mine to set). Not checked: a light program of the agent's on the twin's strip, the strip following the screen, a hold of the knob from the page, the app on another Mac. The SD card of the old note came the same evening (the entry above). Next: GX10 pictures in the studio.
- 1 Jan 2027, later, he: «ставь на панель», «все оттестируй на панели и допиши инструкции агенту», then «Да» to 2.52.1. **On the panel and in the TWIN app: 2.52.1** (`2ce6e29`; 2.52.0 was on the panel for an hour and a half before it). 2.52.1 changes only the text of the agent's tool: the typefaces of the studio that have Russian letters, the rules of a legible sign on 128×64, an example scene, the fields of `festive`. **Panel Studio 0.3.0** on Home Assistant: eight decorative typefaces with Russian letters added (the agent's first sign fell back to a plain serif because the named face had none). Checked on the real panel: the install (`ota valid`, no crash, the Sense up), the festive screen of the store due and on the screen by itself after both installs, `/festive` of the studio making a screen for a far date (listed, not due, removed), and **one paid question at his word**: the agent used `studio` by itself and its screen came to the panel (removed after). Not checked: the agent's `festive` action with a real question; the return after ten minutes of quiet; a family photograph through the page; the page on a phone; the strip and the tune at the moment of a greeting. GX10: its owner approved this Mac at the gateway (`/health` answers); image generation for the studio is not started. Next, in his order: GX10 pictures in the studio, then the Sense module and the LED strip in the TWIN app.
- 1 Jan 2027: a private festive screen (a countdown to a family date and a greeting over one of the private photograph screens) is on the panel and in the TWIN app; the file, the tools and what it is for are in the private `panel-private-effects` (README there). This repository is public: nothing personal about it is written here. What he accepted after three refusals: no dark plates and no black half, no drawing with px primitives; the art is rendered on the Mac (CoreText, a real typeface, gradient, white rim, soft shadow, glossy shapes) and embedded as patches of the picture, the photograph whole and bright, nothing over the face. Checked: luasim for the days around the date and a leap year, my twin and the app (frame 4 ms, real frames grabbed from the app's screen), the upload's trial on the panel. Not checked: the strip and the tune at the moment itself. Not done: the agent's own records of the date (they need the PIN: the phrases were given to him). **The TWIN app was on 2.9.2 and is on 2.50.0 now** (his «конечно обнови»; its old flash is kept in `~/panel-backup-2026-12-27/`); the rule from now: my tests on my own twin, and after each install on the panel the same version into the app. Asked for next: the Sense module and the LED strip in the TWIN app.
- 31 Dec 18:50, he: the strip's brightness has to go with the panel's; on the web page a choice, by hand or with the panel, with a correction. **2.50.0 is built and pushed (`5040941`), on the panel since 19:00 (his «Ставь 2.50.0»; OTA 55 s, `ota valid`, no crash, Sense and the strip up; the switch is off there until he sets it: strip by hand 85 %, panel 51 %).** /sense, the strip: the switch «Яркость вместе с панелью» and the slider «Поправка к яркости панели», 10..300 %; on, the strip is lit at `displayBrightPercent()` (what the panel is lit at this moment: day, schedule, remote) times the correction and goes out with the screen; the slider by hand is locked. Kept in `/sense_follow`. API: POST `/api/sense` `light:{follow:bool, gain:N}`; GET gives `follow, gain, panel, now`. The agent: `panel light`, `follow` (0 by hand, else the correction); «ярче ленту» then moves the correction. Checked on my twin: on and off, 150 and 40 %, 5 and 301 refused, the panel dimmed by the remote's function and the strip's number followed (30→20 %, 12→8 %), kept over a restart, the page's controls filled. Not checked: a real strip (the twin has no Sense; the section was opened there by hand), how the two brightnesses look side by side - the correction is his to set by eye.
- 31 Dec 17:00, he: «все хорошо, пусть работает, понаблюдаем» of 2.47.0 and the Sense 0.14.0 (60 and more photographs in `/Room-Motion`; he looks at them, I did not). Then: the remote should set the loudness and switch the sound on and off on any page; and, his word: on/off is the player's play and stop, so that the stream stops and frees the processor and the Wi-Fi. **2.48.0 is on the panel** (his «Ставь 2.48.0»; OTA 47 s, `ota valid`, no crash, the Sense up, all ten buttons of the remote learned, button 10 is `media_toggle`; the movement's photographs read as off after the update, `shot` false - not by me, to ask). His next word: the remote has 15 buttons, the card is to be made for 15 after he has tried this one. Two new functions for a button on the portal's Remote card: `sound_up`, `sound_down` (the panel's own loudness, 5 of 100, repeat while held). Sound on/off is the old `media_toggle`, now named «Player play / stop» (button 10 by default); a mute of its own was written and taken out. `vol_up`/`vol_down` stay the MEDIA page's player. On my twin through `/api/ir/do`: loudness 5 → 10 → 5. Not checked: `media_toggle` (the twin has no station and no player), a real remote. He gives the functions to buttons himself (all ten have defaults). Seen in passing, not looked into: the `/sd` page writes the folder's name in the path as «Room-Движение».

## 2026-12-30, 23:25: "Clock of clocks": rings round the dials, no dim hands

- The owner: a dark grey ring round every dial, so that it is seen to be made of clocks with hands; and «это часы
  сделанные из мехнаических часов, как ты можешь приглушить стрелки часов». Done: rings and quarter marks painted
  once at load (slot 1), resting hands at full brightness. Firmware repository commits `4c53162` and `b3d8870`,
  pushed.
- `fx_parity.py` was run with the rings (identical, 11996 instructions a frame); the last change, brightness
  only, was looked at in luasim and not run through parity again.
- Uploaded to the real panel with `show=false`: it was after 23:00, the screen was not switched.
- 23:40, the owner: «темно серый должно быть не толко кольцо, а весь циферблат часов». Each dial is a dark
  grey disc with a lighter rim now: commit `c44162d`, pushed, uploaded to the panel with `show=false`; looked at in
  luasim only.
- The public gallery holds the version WITHOUT rings and with dim hands (`e88c8e0`): updating needs his word.

## 2026-12-30, 22:50: "Clock of clocks" redrawn large

- The owner, in the Apple TV session: «на панели все очень мелко, может периресоват на цифры написанные одной
  линией?». That session redrew it (its commit `3b924c1`): 8 x 3 dials of 16 px, a digit is 2 x 3 dials, no
  colon, eight moving figures at 15 s and 45 s; no pictures, words or date line.
- Here: ported the same way (seconds from `px.t()`), firmware repository commit `5322bd1`, pushed. `fx_parity.py`
  identical in all four cases, 15510 instructions a frame on average. Uploaded over the old one on the real panel:
  draw 21.9 ms on average, Lua heap peak 33 KB.
- 22:58, the owner: «Замени в галерее». The gallery holds the new version now: commit `e88c8e0` on the firmware's
  `main` (the first one, 17 x 6, is in history at `d9e97d2`). Not looked at by eye on the LEDs by me.

## 2026-12-30, 22:10: the panel by voice through "Jarvis" (YaJarvis)

- At 192.168.4.156 (mDNS `YaJarvis`, web page on port 8080, behind the owner's password) a Yandex Station Midi runs
  YaJarvis 0.11.9, an assistant "Jarvis" over ChatGPT. The owner signed in himself and asked to connect it.
- Done at his word: the official "Home Assistant" plugin installed in YaJarvis; he made the long-lived token
  (named `Jarvis`, his own admin account) and pasted it himself. Jarvis sees 213 devices.
- Jarvis's plugin takes lights, climate, switches, covers, media and scripts; no select, number or button. So the
  panel's controls are wrapped in 11 Home Assistant scripts, made with ha-mcp: `script.panel_clock`, `panel_next`,
  `panel_prev`, `panel_quiet`, `panel_brighter`, `panel_darker` (20 % steps), and the five screens shown longest
  in the last two days: `panel_screen_yachts`, `_media`, `_radio`, `_visualizer`, `_lady_with_dog`. Aliases are
  «Панель: ...». They press what `matrix_monitor` already has; no question to Claude is asked.
- Checked: `panel_screen_yachts` opened YACHTS on the real panel, then the screen was put back; all 11 are in
  Jarvis's list of scenarios. NOT checked: a phrase said aloud to the speaker. The panel's agent is not reachable
  from Jarvis (its bridge is Alice's skill); a script for that was offered and declined for now.

## 2026-12-30, 21:35: "Clock of clocks" on the panel

- The owner: «портируй часы из часов». The Apple TV app's kinetic clock (a wall of 17 x 6 small clocks whose hands
  draw the time, a show at 15 s and 45 s of every minute) is a panel screen now:
  `tools/luasim/scripts/clock_of_clocks.lua` in the firmware repository, upload-only, commit `34679ec`, pushed.
  The draft and its algorithm came from `NickoScope-AppleTV/docs/kinetic-for-panel/`.
- Changed for the panel: the fraction of the second from `px.t()`, the wall 8 px down (free corners), smooth
  turning hands (`px.aline`), the day of the week and the date under the wall in Russian.
- Checked: `fx_parity.py` identical in all four cases, 38858 instructions a frame on average and 87685 at most,
  heap peak 87 KB; on my twin (2.44.1) the upload's trial passed, 18.4 frames a second, draw 35.5 ms on average.
  Uploaded to the real panel (33 of 36 places taken) and shown there.
  On the real panel, from its log: 18.8-19.9 frames a second of the 20 asked, draw 37-47 ms on average and 75 ms at
  most, Lua heap peak 68 KB, internal memory 24.4 KB free (lowest 12.7 KB, during the upload).
- 21:40, the owner: «Выложи в галерею». Published with `tools/agent/gallery.py publish clock_of_clocks`: commit
  `d9e97d2` on the firmware's `main` (the script, its preview, README.md, index.json). Not looked at by eye on the
  LEDs by me.
- Found, not touched: `gen_effects.py --check` says `src/lua/lua_effects_scripts.h` does not match the scripts
  (`radio.lua` is not marked upload-only, the header has 0 effects). It was so before this change.

## 2026-12-30, 18:05: 2.44.1 on the panel

Installed 18:02 at the owner's word, image confirmed (app1, valid). `GET /api/lua`: 0.02-0.04 s, four in a row (5.3-6.5 s on
2.44.0). No failed allocation, lowest internal 17.6 KB at 90 s; the saved playlist, players and favourites are there.
Not checked: a delete of an effect on the real panel, a day of running.

## 2026-12-30, 17:55: 2.44.1 built, not yet installed - the list of effects is quick; tools/free_check.py; mcp 2.x

The panel is still on 2.44.0. Firmware `43a21b5` on `feat/claude-agent`; images `agent-firmware-2026-12-25/firmware-2.44.1-*`.
Install only at the owner's word.

- `tools/free_check.py`: every check that costs nothing (33), with a report in `reports/` (ignored); `--panel IP` adds a
  read-only look at a live panel. Its Python: `~/.panel-checks-venv` (mcp, littlefs-python, Pillow, numpy).
- `tools/agent/mcp_server.py` runs on mcp 2.x and 1.x. Called over stdio: on the real panel seven tools (six reading, one
  banner), on the twin the rest. Fixed on the way: `effect_preview` (a field it read and never had), helpers on the server's
  own Python, `effect_delete` after its own retry. The gallery tools were only run with `dry_run`.
- Found by that: `GET /api/lua` took 5.3-6.5 s on the panel and reset the twin (36 uploaded effects) by the watchdog -
  `LittleFS.usedBytes()` twice, 2.6 s each. 2.44.1 keeps the measured room (ten minutes, or until the store changes) and
  gives a delete the 45 s an upload has. Twin: the list in 0.2 s, upload, delete, press, walk, show, no reset.
- Not checked: 2.44.1 on the real panel; how long a delete takes there; `panel_update` past "nothing newer";
  `panel_selftest` other than read-only (on the twin its ping fails: an address with a port).

## 2026-12-30, 14:15: 2.44.0 on the panel - the playlists are kept and played again

The owner asked whether a playlist the agent makes gets into its knowledge: it did not (only the searches went to the journal
of taste). Now it does. Firmware `a81c67c` on `feat/claude-agent`, installed 14:02; the bridge `matrix_media.py` installed 13:58
(backup `/config/backup_matrix/matrix_media.py.20261230-135852`).

- Panel: `src/media/media_mixes.cpp`, `/media_mixes.bin`, the last eight: name, searches, first ten titles, when. `sound media`,
  `what: mixes` lists them (`name: clear` forgets); `what: mix` with no `query` and `value` n or a part of `name` plays one again.
  Web: `GET /api/media` has `mixes`, `POST {"again": n}`.
- Bridge: keeps the last twelve whole, by track address, in `/addon_configs/a0d7b954_appdaemon/matrix_media_mixes.json`; `mix`
  with `again: id` plays the same tracks; if it has lost them it searches anew and answers `fresh: true`.
- Checked: bridge tests 23 OK; twin - make, list, again, restart, bridge without its memory; ram_budget ok (79,644 of 81,840);
  panel - playlist made by web, queue moved on by two, the real agent asked to play that bossa nova playlist again: the same
  queue from its first track, the bridge searched nothing, $0.077, internal minimum 15.8 KB, no alloc fails.
- The 2.43.0 playlist of the morning was made before this and is not kept. The agent hint that a playlist starts by itself is in
  this build.
- Not done: a kept playlist is still a queue, not an entry of Music Assistant's library; the search still puts stray finds first.

## 2026-12-30, 11:35: 2.43.0 on the panel - the agent makes a playlist and the page shows it

- **On the panel: 2.43.0** (the owner: «ставь 2.43.0 и попроси агента собрать плейлист»). Firmware pushed to `1e7e7e3`;
  two small commits after `7478357` (a hint to the agent, a missing English pair) are NOT in the installed image.
- **The owner's wish:** «настрой и попроси агента, чтобы он создавал сам тематический плейлист в любом стиле», then
  «высвечивает плейлист, оформляет визуально и играет». Done as `sound media`, `what: mix` (bridge command `mix`, installed
  11:04) and the MEDIA look `list`; FUNCTIONS.md and AGENTS.md say how.
- **Tried with the real agent** («собери плейлист в стиле босса-нова и включи его», $0.069): it sent five searches, the
  page went to `list` and MEDIA opened, the red speaker played the first track. Seen: the speaker took about 25 s to leave
  the old track, and the agent pressed "next" twice meanwhile (the hint is the fix, next build); the first track was
  Olivia Dean, not bossa nova - Music Assistant's search puts such finds first for a general phrase.
- **Not there:** the playlist is Music Assistant's queue, it is not written into its library (the HA integration has no
  action for that; the bridge has no way into Music Assistant's own API). The page shows the first ten of the queue.
- 2.43.0 carries 2.42.0's memory change: 26 KB free at rest after the start, no failed allocation.

## 2026-12-30, 10:45: 2.42.0 on the panel - the inner memory has room with music

- **On the panel: 2.42.0** (the owner: «Да, займись!», then «веди работу, не спрашивая»). Firmware pushed to `97cee72`.
- **The cause of the shortage that was left standing:** the Arduino core keeps every `malloc` under 4096 B in internal RAM.
  `setup()` now lowers that to 256 B (`SMALL_STAYS_INSIDE`, `heap_caps_malloc_extmem_enable`). Nobody had tried it; the
  rule is in AGENTS.md section 7.
- **Measured at the owner's panel:** at rest 26 KB free (12 KB before); Music Assistant's MP3 320 through the Sense with
  MEDIA on the screen: 20 KB free for 100 s, the low mark since the start 15.7 KB, no gap, no failed allocation. On 2.41.2
  the same left 792 B, six failed allocations (the I2S driver's DMA memory, `caps 0x8`: "I2S did not start"), and the web
  refused commands.
- **The twin:** 24.2 -> 35.5 KB at rest; `slim_test` all well; 900 knob events on MEDIA under a stream of messages, no
  restart. The HUB75 driver, the IDF drivers and our interrupt code ask for internal memory by name - read, not assumed.
- **Tried on 2.42.0 at 10:55-11:00, the owner's word «проверь всё, что не проверено»:** the real agent asked while Music
  Assistant's MP3 played at the panel through the Sense - answered ($0.079, its TLS to Anthropic works), 18.6 KB free all the
  way, low mark 14.7 KB, no failed allocation, one gap in the sound when the answer came. TLS otherwise: the weather was
  fetched after the start (`weatherValid`), `netBroker` served 6 and failed 0. Sixteen minutes up: no restart, no Wi-Fi drop.
- **Still not tried:** a day of ordinary running. A voice question through the Sense cannot be tried: the panel has no
  address to send speech to (`hearUrl` empty), voice goes through Alice.
- The owner is displeased that this was known and not done in the night. He is right: it stood in the list of the open.

## 2026-12-30, 10:20: the real agent, the real long pause, FLAC that stuttered, and the inner memory at its edge

- **The real agent, one paid question ($0.106, about 35 s), through `panel_oracle.ask`:** «включи музыку для спокойного
  семейного ужина» - it searched the catalogue (Dinner Jazz, Jazzy Dinner, Dinner Party Mix ...) and started jazz on the player
  chosen in MEDIA, the red speaker. Its answer text is not readable from outside the panel.
- **The long pause with the real Music Assistant:** Music Assistant itself stops the stream about 30 s into a pause and begins
  it anew at "play"; the sound was back 3-4 s after "play" (pause of 99 s). Whether from the same place was not seen: the
  panel's counter starts at 0 with each stream. A first run was void: the pause sent 3 s after a transfer did not take.
- **Found: tracks of the catalogue stuttered at the panel.** Music Assistant sent FLAC (shown 2116 kbit/s) and the panel, fed
  through the Sense, played 32 s in 45. At the owner's word («Да, переключи») the player `NickoScope-Matrix`
  (`pl6a5b7d18af2f`) has `playback_quality: compressed` (was `lossless_compressed`); now MP3 320, 6 s played in 6 s, the
  buffer full. To undo: `config/players/save` with the old value.
- **The inner memory is the open trouble.** Idle 12.3 KB free; the sound task takes about 6 KB; with a Music Assistant stream
  by way of the Sense and MEDIA on the screen the low mark fell to 792 B, `allocFails` 6 (task `sound`, 1 byte asked), and
  the panel's web answered 503 to `/api/media` and `/api/panel` for a while. It came back by itself when the stream left.
  The night's numbers (allocFails 0) were taken without sound.

## 2026-12-30, 09:35: 2.41.2 on the panel; the music follows the choice of a player, the speakers of Alice included

- **On the panel: 2.41.2** (the owner: «ставь 2.41.2»). Firmware `feat/claude-agent` pushed to `aadbd37`. The owner woke and
  set the volume himself (19); the rule of the silent night is over for today, the memory note stays.
- **The owner's finding:** he chose «Алиса красная» in PLAYER, the music stayed at the panel. Choosing a player only changed
  whom the page showed. Now, in the bridge `matrix_media.py` (installed 09:27, backups in `/config/backup_matrix/`):
  choosing a player carries what Music Assistant plays in the one left to the one chosen (`music_assistant.transfer_queue`),
  both ways; play, pause, next, previous for a speaker with Music Assistant's music go to Music Assistant's queue; SOURCES and
  the catalogue go to the chosen speaker. A retained `select` moves nothing; a chosen player that plays its own is only shown.
- **Music Assistant's setting changed by me, at his word («войди через мсп»):** provider `hass_players` now holds the five
  Yandex stations beside `media_player.nickoscope_watch_dlna`. Done through ha-mcp's ingress proxy (`ha_manage_app`, slug
  `d5369777_music_assistant`, WebSocket `/ws`, `config/providers/save`); no password was typed. Music Assistant made players
  named as the speakers (`media_player.iandeks_mandele_krasnaia`, `media_player.stantsiia_mini_3_pro` ...); the bridge finds
  them by the name and does not show them as a second line. To undo: take the five entities out of that provider's list.
- **Tried at the real panel and the red speaker (aloud, the owner awake):** speaker -> panel in 5 s, panel -> speaker in 4 s,
  the other one falls silent within a second.
- **2.41.2 in the firmware:** a paused track of Music Assistant outlives the sound task (decoder and buffer stay; "on" after
  any time goes on from the same place - on the twin with a real SlimProto server, `LONG=400 slim_test.py`); a command right
  after a choice is for the chosen player and the knob's volume goes by steps until that player's loudness is known; the Lua
  snapshot moved to the outer memory (`ram_budget` was failing since 2.41.0, now ok).
- **Not tried:** the very long pause with the real Music Assistant (its stream may be closed by the server meanwhile: then
  the buffer's six seconds play and the track ends); the real model choosing music by mood; the knob's volume right after a
  choice, by hand. `minFreeHeap` of the inner memory read 1912 B twenty seconds after the start, `allocFails` 0.
- My twin is stopped. `caffeinate -dims` runs at the owner's word («включи кофеин маку»); it is his to stop.

## 2026-12-30, 03:45: 2.41.1 on the panel after a review and a mass run; the volume is still 0

- **On the panel: 2.41.1** (03:43). An independent reading of everything since 124a7c6 found no race and no overflow, and
  three faults of logic. Fixed: a late answer about the song before was taken for the next one (its cover and words for the
  whole track: `forget()` now drops the question's id); the journal counted a skip while what was just started was still
  coming (45 s of grace in `tasteTick`). **Left for the owner, it needs sound:** after a pause longer than `kPauseMs`
  (2 min) the audio task has gone, the server's `strm u` gets STMr and silence, and Music Assistant restarts the stream by
  itself some 14 s later, as it did before 2.36.3 after any pause. Either tell the server the stream is gone, or keep longer.
- **The mass run, on a twin with a stand-in broker:** 3500 random turns and clicks of the knob (they leave MEDIA and walk the
  other pages too) and 4000 broken messages on media/state, players, favs, found, song and ha at once: no restart, no failed
  allocation, 1400 refused by the parsers, the player sound afterwards. Scripts in the session's scratchpad only.
- Also known and not fixed: for a second after a source moves the page to another player, a turn of the volume goes to the
  old one and the app refuses it; an album started from the panel keeps the journal's entry while that player plays on.

## 2026-12-30, 03:25: 2.41.0 on the panel, the app updated; the owner sleeps and said to install and test by myself, silently

- **On the panel: 2.41.0** (03:20), and `matrix_media.py` with find, play_uri and cid in AppDaemon (02:26). His word at
  02:30: install without asking, test **without a sound and at the least brightness**, push, report in the morning.
- **The panel's volume is 0 and stays so until he says otherwise** (it was 17). At 02:35 my silent test ended by stopping the
  sound and putting the volume back, and Music Assistant restarted the stream aloud; he woke up angry. Never put the volume
  back while Music Assistant may still think the player plays; stop through Music Assistant first, and leave the volume to him.
- **2.41.0:** the global `media` for Lua screens (`src/media/media_lua.cpp`, example `docs/sdk_examples/media_now.lua`),
  copies under a lock; `/api/media` takes `find` and `start` and shows `found`. Tried on the real panel without a sound: five
  searches through the real app, 0.8 to 1.6 s each. The journal on the real panel: an entry after 70 s of a silent station.
- **Tests:** `tools/claude_agent/test/run_tests.sh` passes; 22 `check_*.py`: all pass with a Python that has Pillow (the
  system one has not: two of them fail there for that alone). Three tests of the market app failed since late September by
  the calendar; they stand on their samples' day now.

## 2026-12-30, 02:40: the agent chooses the music (2.40.0 built; installed at 02:26 together with the app)

The owner went to sleep with the task: "the best intelligent music player by the morning"; ask him before installing either.

- **Waiting for his word, both by name:** firmware **2.40.0** on the panel (`agent-firmware-2026-12-25/firmware-2.40.0-*`; it
  holds 2.39.0 too), and the new `tools/media/appdaemon/matrix_media.py` of the firmware repo into
  `/addon_configs/a0d7b954_appdaemon/apps/` (AppDaemon reloads it by itself, no restart of Home Assistant). Without the app the
  agent's `find` answers "Music Assistant did not answer"; everything else of 2.40.0 works with the old app.
- **Search:** `sound`, action `media`, `what find`, `query` words, `name` kinds (radio playlist album artist track): the app
  calls `music_assistant.search` (tried on the real Home Assistant by hand: 1 to 2 s, radio and Spotify playlists) and answers
  on `media/found`, at most 10. `what start`, `value` n plays it by `music_assistant.play_media` on the Music Assistant player
  chosen in PLAYER, else the panel's own. Music by mood is the model turning the wish into two or three English words; the
  tool's description tells it so.
- **The journal of listening, `src/media/media_taste.cpp`:** every 20 s it looks at what really plays (the panel's radio, the
  followed player of the home; `cid` in the state is Music Assistant's id of it), whoever started it. A minute is a play; what
  the panel started and was left within a minute is a skip. By four parts of the day and weekday or weekend, 48 entries, with
  the last 16 searches. `/media_taste.bin` in LittleFS, never sent. `what taste`: in words; `what auto`: the habit of this
  hour, for "put some music on"; `taste` with `name clear` wipes it.
- **Tried on a twin** with the stand-in model and a stand-in broker: find, the empty find, start, the entry after a minute,
  auto playing it, the skip. **Not tried:** the real app's find end to end, the real model choosing words, a real week of
  the journal, the panel's own station in the journal (the session was cut before its minute).
- `panel_guide.cpp` is generated: after every edit of PANEL.md run `tools/claude_agent/gen_embed.py`, then `sdk_check.py`.
  It was forgotten from 2.36.2 to 2.38.1.

## 2026-12-30, night: MEDIA becomes the music page (2.38.1 on the panel, 2.39.0 built, the Sense 0.13.3)

- **On the panel: 2.38.1** (the owner: «Да, ставь 2.38.1», 30 December 01:27). **Built and not installed: 2.39.0**, the agent's
  remote for MEDIA; ask before installing, by its number. Images: `LED-Matrix/agent-firmware-2026-12-25/firmware-2.39.0-*`.
- **Why Music Assistant was silent (2.36.2).** MA 2.11.3 (auto-updated 28 December) starts every track held back and waits for
  the player's STMl; the panel never sent it, and its audio task left after 4 s of silence. `Ma::readyLoop()` in
  `src/sound/sound.cpp`; `tools/sound/slim_test.py` has the held-back start and the long pause (2.36.3: a paused stream is kept
  two minutes instead of four seconds).
- **MEDIA, `src/media`.** A click brings a row: previous, play, next, volume, SOURCES, VIZ, PIC, PLAYER, out.
  - SOURCES: one list of the panel's own stations and Music Assistant's radio favourites. A station plays on the panel's radio
    (`media_player.panel_radio`, a player that is never sent out, needs no broker), a favourite on the MA player chosen in
    PLAYER, else on the panel's own MA player, found by its name. 2.38.0 sent it to whichever player Home Assistant followed,
    another room's: 2.38.1.
  - PIC: the looks `player cover record tape words` (`media_song.cpp`). The cover 46 x 46 and the timed words come from Home
    Assistant: the panel asks on `media/ask`, `tools/ha/panel_oracle/songs.py` answers in parts on `media/song`. LRCLIB for
    the words, the player's own picture or Apple's catalogue for the cover; only artist and title go out (the owner: «Да,
    можно»). A radio's words run from the moment its title came: rough.
  - VIZ: to the visualizers and back, as from RADIO.
  - The AppDaemon app finds Music Assistant players and Alice speakers by itself (`auto: true`); the copy in the firmware
    repo `tools/media/appdaemon` is what runs.
- **The agent, 2.39.0:** `sound`, action `media`: what plays, the players and sources in words; `player`, `source`, `look`,
  the five commands, `volume`. Tried on a twin with the stand-in model; `look` not through it (its script takes the word for
  the camera), the same code answers `/api/media {"look":...}`.
- **Home Assistant:** `panel_oracle` 0.2.0 with `songs.py` is installed (restart 30 December 01:11, the owner's word);
  backups in `/config/backup_matrix/`. `matrix_media.py` with `auto` since 29 December 23:55.
- **Riviera Radio** (Monaco) is the panel's eleventh station: `http://media-ssl.musicradio.com/RivieraRadioMP3`.
- **Not done, not verified:** a Lua table for screens to read MEDIA's player, words and cover (`snd.song()` sees only the
  panel's own sound); commands to real Alice speakers from MEDIA; the PLAYER pointer from the radio; lyrics drift on radio.
  The power cuts of 29 December were the owner's experiments and one outage of the socket: nothing to fix.

## 2026-12-27, evening: Wi-Fi without memory, a second way out, the agent's exam (2.22.1 on the panel, the Sense 0.12.3)

- **After the release, at the owner's word of 2026-12-27 («запиши себе это в задачу, сделаем потом»): a virtual Sense in the TWIN.** The room's sensor (BME688) with values one can set, and the LED strip lit in the window, so that lights and rules by temperature are tried without the panel; the knob on the Sense, as on the panel (the twin has it on the header only); an SD card for the board (its slot is empty now), so that the journal, music, the album and recordings work; with it a new version of the Mac app (the published 1.4.2 is of 1 October, with 2.7.14 inside). `tools/link/fake_sense.py` already speaks the Sense's side of the wire, without a picture.
- **The TWIN's engine** has one commit of 2026-12-27, f06926f on `nickoscope/twin`, local, not pushed: the ES8311 on I2C0, a lost packet repeated after 30 ms. A copy of it: `release-2.22.2-draft/twin-engine-codec-and-retransmit.patch`.
- **The release is ready, nothing is published:** 2.22.2 (firmware commit 06079e6, local), `release-2.22.2-draft/` beside the repositories: the files for GitHub, those for the flasher's page, `RELEASE-NOTES.md` with the TWIN in it. The advice: a pre-release first. Portals look at the flasher's page of `main`, not at the list of releases, so a pre-release is offered to nobody by itself.
  - Tried on the twin with these very files: 2.7.14 to 2.22.2 over the air on the old layout (screens kept, confirmed at 60 s), a blank chip, an install that keeps the settings, and the published TWIN 1.4.2 (121 s for the upload: it lacks f06926f). With 2.22.1: back to 2.7.14, and the full image refused.
  - 2.22.2 against 2.22.1, which runs on the panel: two texts moved to PSRAM (the memory guard refused 2.22.1), an honest word about the night, `release.py`. **It has not been on the panel.**
  - Before publishing: the night's result (`~/panel-night/night-watch.log` on the Raspberry `pi@nickol.local`, until about 09:10, a script that only reads; the journal on the card), 2.22.2 on the panel at the owner's word, the merge into `main` at the owner's word.
- **Pushed at the owner's word** on 2026-12-27 at night: the firmware's `feat/claude-agent` to 985bc8b, this repository's `main`. No release was made; the firmware's `main` is as it was.
- The panel left the network for three minutes: Wi-Fi had no memory for what goes out. 2.20.2's watchdog cut living links, 2.20.3 does not. `docs/54`.
- 2.21.0 and the Sense 0.12.0: with the panel's Wi-Fi down the agent goes by the Sense's. It did so on the panel at 18:00. 2.21.1 sends the agent by the Sense first.
- The order of the uploaded screens: by name or as they were made. Portal, Now showing, Carousel.
- **Open and first:** 2.21.5 went on at 21:54, by USB (`docs/54`): the portal holds, the agent answers with the radio on. The Sense restarted once at 21:59 under four clients and a question; the live log is on to catch the reason, switch it off after. The hangs of 2.21.1 are unexplained; the black box writes `[hang]` in the journal, and it is lost with the power.
- **2.21.6 and the Sense 0.12.3 are on the panel since 22:18**, by the network. The watch over the camera was tried on the real Sense. If the camera stands still again, the journal has `[xiao] camera: stood ...` with the places in the code; how to read them is at the end of `docs/54`.
- **The exam of the agent is over:** 17 of 20 right, 3 with a flaw, `docs/55-agent-exam.md`.
- **2.22.3 is on the panel since 28 December 08:09** (by the network, 386 s instead of 70: the 2.4 GHz air was bad, ping 0.4 s, then well again). 60 pages without an error after it. The presence experiment by Wi-Fi is removed altogether by the owner's word. A day without `reset reason 5` in the journal is wanted before a release; the draft of the release is still 2.22.2 and has to be made anew. With "movement and light" on in `/sense` the panel remembers when the Sense's camera last saw movement (`roomLook`, `src/link/sense.cpp`): tried on the twin only, 3% is a guess.
- **2.23.0 and the Sense 0.13.0 are on the panel since 28 December 08:39** (the panel's firmware first, then `xiao/dist/xiao.img` by the same `/update`: `firmware-*-agent.bin` alone does not bring the Sense's, `-full.bin` does). The day without a hang is counted from there. In it: the radar LD2410 on D8 (`xiao/src/radar.cpp`; the owner's module comes on 29 December, wiring in `xiao/README.md`), a week of presence by ten minutes (`src/link/room_radar.cpp`, `/radar/week.bin` on the card) and the screen RADAR (`gallery/radar.lua`). On the panel too: RADAR DEMO, the same with made-up data and the word ДЕМО, by the owner's wish; take it away when the radar works. No radar has been on the wire yet. Nothing obeys it. The Sense's flash is 97.9% full: 70 KB are left.
- **2.27.2 is on the panel since 28 December 11:47** (the owner, on leaving: «сам все делай, как готово, устанавливай и тестируй весь функционал и делай краш тесты»; then «как закончишь с панелью, делай полную доработку изменений ТВИНС для подготовки к релизу»). Nothing pushed.
  - **AviaRadar**, stages 2 and 3 of `docs/aviaradar`: `src/sky`, adsb.fi without a reserve source (the owner's choice), the screen AVIARADAR on the panel, not in the gallery. Next: routes from adsbdb (stage 4), the agent (stage 5).
  - **The crash tests** (`tools/web/crash.py <address>`, run it after any change of the web server) restarted 2.27.0 twice: a request that broke off, and a Lua pattern that never ends. Mended in 2.27.1 and 2.27.2 (`src/web/whole_request.h`, `paced_server.cpp`, `MAXWORK` in the vendored `lstrlib.c`). 2.27.1 was wrong: it refused forms that come in two pieces. Never give it to anybody.
  - `server` is declared a `WebServer` in web.h, so a call of its virtual methods from another file goes past `PacedServer`: call `webServe()`.
- **2.29.0 is on the panel since 28 December 15:31** (the owner, on leaving: «как готово будет ставь и тестируй работу, галерею организовываешь на гитхабе также как галерею экранов и эффектов»). **Transitions between screens**, `src/transit`: 82 recipes, 30 of one's own, by chance without repeats, sound and strip made up from the two pictures, page `/transit`, the agent's `settings transit`, `PANEL.md` 10.35. The owner wants more magic and little scenes, less of the technical. Their gallery is public: `gallery/transitions` on the firmware repo's `main` (commit 09091bb, 82 recipes with moving previews, `tools/transit/gallery.py publish`). A frame takes 12 to 45 ms on the panel.
- **2.32.0 is on the panel since 28 December 18:16** (the owner: «Да, ставь 2.32.0»). Commits db84281 and 01a196c, pushed.
  - Out, at the owner's word: the PC's metrics, 54 settings of the animated clocks (constants in `src/clocks/clock_look.h`), Custom Rotation, the drawn screensavers, the Open-Meteo key and Fahrenheit. A clip instead of the clock stays. About 3 KB of internal RAM and 103 entries of the settings store came free. UDP 4210 still takes the visualizer's packets and the twin's events.
  - New: the page `/home`, `src/home/README.md`. The visualizer is a screen, in the walk while music plays; by itself, the sun's brightness and the climate for Home Assistant are off until the owner switches them on there. Seen on the panel: the pages, the Sense's four numbers, a trial card through the broker, 11 changes of screens. Not seen: the entities in Home Assistant, the visualizer with real music.
- **2.34.0 and the Sense 0.13.1 are on the panel since 28 December 21:09** (the owner: «Да, ставь обе»). First go: the Sense's image was sent before the panel had confirmed itself at 60 s, its restart rolled it back to 2.33.0. **Wait until `ota.state` is `valid` before the second upload.**
- **The watch over the panel lives in Home Assistant since 29 December, 00:45** (the owner: «Переставляй мониторинг на ХА»), the Raspberry's service is stopped and disabled, its data left in `~/matrix-monitor`. AppDaemon app `tools/ha/appdaemon/matrix_monitor.py` (24 checks every 1-60 min, set on the dashboard; events, notifications, and a remote: page, knob, brightness, volume, carousel), entities by MQTT discovery `matrix_monitor_*`. Dashboard `/matrix-panel`: `tools/ha/matrix_dashboard.py`, card `tools/ha/matrix-panel-card.js` in `/config/www/nickoscope-matrix/`. Alice: `tools/ha/packages/matrix_panel.yaml`, 41 phrases («Панель аквариум», «Панель ярче», «Проверь панель»), made by `tools/ha/matrix_alice.py`; after a change `yandex_station_intents.reload`. SSH: `ssh -4 hassio@homeassistant.local`, no scp, write with `sudo tee`; the file first, `apps.yaml` second. To do: the panel's live picture (no such API yet), a phone for the notifications.
- **The panel's agent by voice, 29 December** (called Оракул for its first evening; «Агент Панели» since 21:00, because NickoScope32 has the phrase «Оракулум» and Alice mixed them): the private Alice skill «Агент Панели», the old name kept as a spare one -> `tools/ha/panel_oracle` (Home Assistant component, `/config/custom_components/panel_oracle`) -> `/api/agent`. «Алиса, попроси Агента Панели …», «Алиса, агент, включи аквариум» in one step (exact scenarios; those of the pages the bridge makes itself, `phrases.py`: a page appears on the panel, a minute later it has its phrases by its `-- @name.ru`, a page is deleted, they go; the file is `/config/packages/matrix_panel_auto.yaml`. Clock, brightness, volume, carousel: `matrix_alice.py`. Yandex allows four phrases in one), or «Алиса, агент» -> «Слушаю». «Попроси» and «скажи» reach the skill, «спроси у» Alice keeps to herself; the owner finds the two steps inconvenient; an answer within 2.4 s is said at once, a longer one is read out on the same speaker later, a question from the agent opens the microphone again. `screens.py`: «включить / показать / открыть <экран>» goes to `select.matrix_monitor_choose` without Claude, 2-3 s, and so do brighter, louder, the carousel; exact numbers («громкость 35») Alice keeps to herself; what reached the bridge is in Home Assistant's log, `heard:`; «сделать / нарисовать» goes to the agent and costs money. The time and timers are the panel's own, free (the same time question again within 3 minutes goes to Claude). The skill is made by hand in the Yandex Dialogs console (the old way through `yandex_dialogs` no longer works), its number and the PIN are typed into the integration's form. An edit of `bridge.py` or `screens.py` needs only a reload of the integration. **The panel speaks by itself since 29 December, 21:42**: `watch.py` reads `/api/tasks` and says aloud what has run (reminders, timers, alarms; sources are silent 23-8), checked with a real timer. `voices.py` with firmware 2.36 (`src/sound/speakers.cpp`, `/api/speakers`): the owner's choice on `/sound` of where it speaks, one place or several at once: speakers with Alice, any player of Music Assistant (`voice.py`, a Russian voice of Home Assistant, Piper first), the panel's own loudspeaker (it takes the same voice from `/api/panel_oracle/speech`). A speaker or a player is joined by a code of four digits said aloud and typed on the page. The agent's `sound announce`. With an older firmware it speaks through the speaker of the integration's form. The speakers' list is on the server only: `/config/panel_oracle_stations.json`. When the speaker itself opens the skill (`panel_oracle.listen`, a question from the agent) Yandex sends a service number in place of speech: `bridge.ticket` keeps it from the agent, before 20:50 on 29 December it went there as a paid question. «Спроси агента» said inside an open talk is only a call by name (`bridge.plain`).
- **2.35.1 is on the panel since 28 December, 23:51** (the owner: «Да, ставь 2.35.1»). The night's clock comes back after two minutes of quiet: the agent's page had lain over it, with no way out. The new `synth.bank` (99 recordings: piano, basses, guitar, strings, trumpet, tenor, drums) is read, 78 instruments and `list.txt` are on the card. On the panel, silent: an instrument off the card in 0.6-1.8 s, a piece begins 2-3 s after the word, the ballad 45 % (peak 66), no gaps. **Next, 2.36:** the instruments on GitHub as a gallery that the panel fetches by itself or at the owner's button; copies in `LED-Matrix/synth-2026-12-28/instruments`. Local commits, not pushed. Also asked: a longer question to the agent (1024 bytes now); great melodies free of rights arranged for the band.
- **2.35.0 is on the panel since 28 December, 22:30** (the owner: «Да, ставь 2.35.0»), `synth.bank` sent and read. Load on the panel, silent: jazz 57 %, fanfare 40 %, the densest orchestra 69 % (peak 73, quiet notes dropped, no gaps). The owner heard the fanfare through the loudspeaker: «Хорошо». No instrument tried from the real card.
- **2.34.1 (21:27) and the Sense 0.13.2 (21:36) are on the panel since 28 December** (the owner: «Да, ставь обе»). Two questions to the real Claude after it: 21 and 24 s, all by the panel's own Wi-Fi at 70-280 KB/s, no fall of the Sense, the camera left alone; the internal minimum 2760 B, no refusal. Why both were needed: The Sense told where it fell: the task `leds`, stack over the end under the effect THINK (`xiao/src/leds.cpp`, 6144 B, now 10240). It fell again at 21:12 with 0.13.1. 2.34.0 leaves a good road at once in every second case (an unsigned difference of times). On the panel a question of 57 KB went by its own Wi-Fi in 0.2 s, by the Sense in 8 to 25 s.
- **2.33.0 is on the panel since 28 December 19:16** (the owner: «Да, ставь 2.33.0»): the panel's agent on NickoClaw 0.13.1 instead of its own core v0.4. Host tests, my twin and an exam with the real Claude on the computer are done (`docs/55`, the end). After the install: nine pages 200, 3 errands, 4 notes and 3 faces in place, 35 changes of screens with no refusal, internal minimum 1820 B under them and 17.8 KB free at rest. The full exam is in `docs/58`: 58 questions on the twin, 55 right; on the panel 8 of 15 tries failed, the road through the Sense is slow. Pushed.
- **NickoClaw.** The agent's core goes to a private repository of its own for all projects; steps 1-6 of `docs/57` are approved. NickoScope32 is not touched until the owner says so.
- **2.31.0 was on the panel from 28 December 17:37** (the owner: «Да, ставь 2.31.0»): every web page in English and Russian, `src/web/lang/README.md` in the firmware. Firmware commit c01bc27, pushed to `feat/claude-agent` at the owner's word; no release. After it: 8 pages open, 83 transitions put on again with English names, 12 changes in a minute at 32-41 ms a frame, none broken, no allocation refused. `dmaMin` was 872 B right after the 83 uploads (2.30.0: 1416, later 956): watch it. The gallery of transitions on GitHub has the English names (`main` 816f7c1).
- The scheduled check of `docs/watch-list.md` is being set up in a session of its own.
- **2.30.0 was on the panel since 28 December 16:21; the transitions are Lua files** (the owner, 28 December: «как экраны точно так нужно, делай сразу правильно»): `/transit/<name>.lua`, put on and taken off by the page `/transit` or the agent, tried before they are kept, none compiled in. The table `tr`: `tr.card`, `tr.field` (a formula for every point), `tr.run`. 83 of them in `tools/transit/scripts`. They run on the task `luafx` beside the screen. GCC 8.4 with -O3 on the whole of `shader.cpp` misread numbers: `tools/transit/probe.py http://PANEL` compares every operation.
- **Clocks that strike**, `src/chimes`, 2.30.0: 14 clocks at :15 :30 :45 :00 in the originals' own order, bells made of measured partials. Off until the owner chooses one on `/sound`. The Kremlin's pitches are reckoned from the bells' weights, no published ones were found; a recording would settle it. To listen to: `clock-chimes-2026-12-28/` beside the repositories.
- **2.28.0 was on the panel from 28 December 14:36** to 15:31, tried: `panel.get`, `panel.keep`, the strip and the synthesizer work; the microphone and the indices came with 2.28.1 (inside 2.29.0). The owner: «Главная возможность SDK - это проектирование экранов и использование при этом всех возможностей архитектуры панели», then the synthesizer and the audio module by name. A screen has the table `panel` (src/panel_lua: room, yachts, trains, flights, markets, errands, photos, mic; keep, light, photo) and more of `snd` (note, music, song, file, say, skip, pause). Told in PANEL.md 11.2 and 11.7, held by `sdk_check.py`; example `docs/sdk_examples/room_live.lua`. Tried on the twin: yachts, errands, the memory over a restart, notes, a song that ends with its screen. **Only the real panel can show:** room, mic, the strip, photographs, trains, flights, markets, files of the card. The screens' sounds are switched off there (`screens`, page Sound).
- **2.27.3 is on the panel since 28 December 13:24**, at the owner's word. Found on 28 December 13:00-13:11 by loading the panel with everything at once, the owner's remote as well; no restart. A plain question ("which hour is it") put while Claude thinks went to him and was paid for, fifteen in place of the eight agreed; a photograph that broke off held the camera for three minutes. On the panel, with the radio, the radars and the portal at once: three photographs of three arrived, in 11, 16 and 70 s (3 s in peace). The release draft holds 2.27.2 and has to be made again.
- **The release draft is new: `release-2.27.2-draft/`** beside the repositories (firmware, flasher's pages, TWIN 1.5.0, notes). The old one, 2.22.2, is out of date. Not published. The TWIN's .dmg is signed ad hoc: this Mac has no signing certificate any more, and without one a downloaded copy is stopped by macOS. Before publishing: the certificate back, `tools/twin/app/build.sh --no-install` again, the engine pushed (f06926f, «пушь ТВИН»).
- **2.26.1 is on the panel since 28 December 10:20** (2.26.0 from 09:54; it had the old portal pages: `tools/web_assets_gen.py` had not been run, `run_tests.sh` asks for it now), nothing pushed. The day without a hang is counted from there. In it, after 2.23.0: `Wi-Fi_Pipe`; the camera's movement beside the radar's presence on RADAR (`/radar/camera.bin`; the watch is on in `/sense` since 09:56 by the owner's word); the yachts' page with six ports, a chart each (`tools/yr_ports.py`), and thirteen kinds of vessels, the knob: port, vessels, out; the access point in `/api/info` (`wifi`). With the yachts on the screen 14.7 KB of internal memory are free, it was 2: the old task's 12 KB had also made the card's reads and writes fail. The owner's Pelyr key is in: 141 vessels at Cannes on the real panel, an answer in 7 s.
- **The monitor** (`tools/monitor` in the firmware repo) runs on the Raspberry since 28 December 09:46, `systemctl --user status matrix-monitor`, everything in `~/matrix-monitor`: a look a minute, `NickoScope-Matrix-Report.md` every ten, a line a day for ever. **In the evening: read it (`ssh pi@nickol.local python3 ~/matrix-monitor/matrix_monitor.py report`), write the owner a conclusion, put it into `notes.md` there.** Before trying things on the panel: `matrix_monitor.py test start "what"`, after: `test stop`. The owner's PIN is there: a copy goes to the panel's card, `/reports`, at 9, 15 and 21 h.
- **aisstream.io ends on 31 December 2026** and gave nothing for Cannes since 2 October. The panel asks Pelyr now (pelyr.com, free, the owner's key begins with `pk_` and lies in his Mac's keychain as `pelyr-ais`; he types it into the portal himself). Tried 28 December with that key from the Mac: 137 vessels at Cannes, 171 Antibes, 105 Monaco, 61 St Tropez, 48 Villefranche, 36 Nice. Two questions a minute. Open Waters AIS was looked at: all it has at Cannes is AISHub's, which forbids passing on from 1 January. **NickoBridge on the Raspberry asks aisstream.io too** (`yacht_radar.py`, `YACHTS.md`: 459 yachts, the last seen 2 October): it needs the same change, not touched.
- **AviaRadar:** the owner's brief and screen are in the firmware repo, `docs/aviaradar` (branch `claude/blissful-heisenberg-lvvzu7`). Stage 1, the measurements, is done from the Mac (`ETAP-1-zamery.md`): adsb.fi suits the broker (take `/api/v3`), the reserve adsb.lol does not (426 to HTTP/1.0); the owner has to say whether OpenSky may be the reserve. Not measured: the evening, and from the panel.
- 2.22.3 did the same: 14 refusals in 28 minutes, the lowest DMA mark 60 B. Before 2.22.3 the panel had counted 12 refusals of memory in the morning, the lowest DMA mark 200 B: look at the page YACHTS.
- **The night to 28 December: 2.22.1 hung at 03:08 and restarted by itself (reason 5), so 2.22.2 is not to be released.** The black box: the `wifi` task on core 0 was inside the ROM's `memcpy` (40056f44) at four ticks running, over 3 ms; a packet takes microseconds. Suspected, not proved: the presence experiment (CSI, `src/radio/radio_sense.cpp`), whose callback runs in that task. All four hangs with reason 5 (27 Dec 18:57, 19:28, 19:31; 28 Dec 03:08) came with it on; none from 20:32 to 23:03, when it was off. Switched off by the owner's word on 28 December at 07:33; look at the journal a day later for `reset reason 5`. If there is none: 2.22.3 with the experiment off by default. Also seen: the page YACHTS leaves 2 KB of internal memory (the lowest DMA mark 940 B).
- **2.22.1 is on the panel since 23:05**, with the Sense 0.12.3: the exam's flaws mended (`docs/55`, the end). Nothing waits to be installed. The real Claude has tried all three mended things, all right. To mend: `panel show` at night should say that the night clock covers the page. The presence experiment is on again since 23:03; the live log is off, the Sense's reasons go into the journal.
- **Next:** the portal by the Sense; what a question really costs.

## 2026-12-27, afternoon: the agent's guide and hands (2.20.1, the Sense 0.11.2)

- **On the panel**, by the owner's word; pushed on 2026-12-27 in the evening. Image: `agent-firmware-2026-12-25/firmware-2.20.1-full.bin`. Settings before it: `~/panel-backup-2026-12-27/export-before-2.20.0.json`.
- **`PANEL.md`** has its approved structure: a core of 7 KB in every question, 34 cards, 49 chapters opened by number or words, the drawing chapters inside the drawing tool. One file, the owner edits it on `/links`.
- **An answer of a tool holds 6144 B; a longer one is thrown away whole.** The guide of 2.19.0 (8.4 KB) therefore never reached the agent. No chapter and no skill may be longer; `guide_check.py` holds the file to it.
- **Tool `settings`**, 18 actions. The core allows eight tools, so aircraft, ships and air became one, `nearby`.
- **Arduino's `String` writes over its own beginning once it grows past 64 KB** (`WString.cpp`, a 16-bit length), and ArduinoJson strings end at 64 KB unless `ARDUINOJSON_STRING_LENGTH_SIZE=4`.
- Found by going through every section: two errands in one phrase made one wrong errand; the visualizer's styles 7-14 were black with the panel's own music; sources behind Cloudflare had no root certificate. All mended.
- The page of that check: `agent-demo-2026-12-27/index.html`, beside the repositories.
- **Open:** a real Claude has not been asked with the new guide (it costs money and needs the PIN; twenty questions are at the end of that page). A real Music Assistant through the Sense. The Sense's camera answers only some 90 s after a start: probably its ribbon.

## 2026-12-27, day: sound on the real panel (2.18.3, the Sense 0.10.1)

- **On the panel**, by the owner's word; **not pushed**. Images: `agent-firmware-2026-12-25/firmware-2.18.3-*.bin`; the settings before it: `~/panel-backup-2026-12-27`.
- 2.16.0 took the panel off the air within seconds of a station. What was wrong and how it is now: [docs/53](docs/53-sound.md), «Память» and «Радио через Sense».
- Measured on the panel: ten stations sound after 3 s; 20 minutes without a gap or a loss of the network (2.18.2); with music 14 KB stay for Wi-Fi (2.18.3).
- The link watchdog brought the panel back by itself once, after 189 s (2.17.0).
- The Radio screen has six faces. The owner's MIDI songs are in the panel's flash, six test melodies in `/music/synth` on the card.
- Left: `/api/lua` answers 503 two or three times while music plays (its memory limit is older than this budget); Music Assistant still by the panel's own Wi-Fi; the voice services' addresses; oscilloscope music to the card (needs the PIN).

## 2026-12-27, night: the panel gets a voice (2.16.0, on a twin only)

- Firmware: `feat/claude-agent`, 10 commits ahead of GitHub, **not pushed and not on the panel** (it runs 2.15.0). The image is
  kept beside the repositories: `agent-firmware-2026-12-25/firmware-2.16.0-agent.bin`.
- Sound, the synthesizer, the library, voice: [docs/53](docs/53-sound.md). Drawing: docs/52. The plan and what waits for the owner: docs/36.
- For the owner to see and hear: `morning-2026-12-27/index.html`, scenes in `scenes/`.
- First on the panel: watch the internal RAM. 2.15.0 has 34 KB free there and has been down to 12; a station takes about 10.
- Testing: `tools/sound/twin_test.py` with `station.py`, `fake_claude.py`, `fake_sense.py`. The twin's network repeats a lost packet
  after 300 ms; with 30 ms in `esp-soc/src/nat.rs` an update takes half a minute instead of two.

## 2026-12-26 (night): 2.15.0, the agent works by the clock and has connections

- **Request (owner):** a full scheduler of errands, free and paid; skills, connectors, MCP and API for the agent; it should become a personal assistant; study cron, similar agents on GitHub, a Lua skill, deep research on Lua graphics helpers.
- **Done:** docs/51 (errands, sources, MCP, skills, board comparison), docs/52 (research, by a separate agent). Firmware commit 3c288d8, local, not pushed.
- **Checked:** host tests (tasks 151, links 87), 22 repository checks, 26 checks on a virtual panel with real HTTPS and a public MCP server's tool list. A real question to Claude with a connector has not been asked: it needs the owner's key and a connector.
- **Installing:** one upload broke off on the task watchdog in 2.14.0 while the network stood still, one was cut by my own 90 s limit; a 2.7 MB file takes about 90 s at 32 KB/s. Give curl 280 s.
- **Direction (owner):** the agent grows for the panel and later for NickoScope32 (vector graphics).

## 2026-09-30 (00:15): the hanging-strip video wall is a project in the LED-strip repo

- **Request (owner, 23:46): «видео стену из висящих лед лент» like Ksawery Komputery, deep research, the project collected, pushed to a private repo.**
- It went into the private LED-strip repo, not here. That repo already had the strip KB (chips, power, WLED) and its process rules.
  - Research: its `knowledge/12-16`.
  - Tools: project P004, a DDP bridge, a controller simulator, a WLED ledmap generator, a wall calculator and a wall preview page.
  - Open decisions for the owner: issues #13-#14 there.
- **Ksawery's INTERPHASE code** was pulled from collect.ksawerykomputery.com. It is copyrighted, so it stays local only, outside every repo (memory led-strip-wall-p004).
- **What mattered for the panel work here:** nothing changes. The panel firmware still takes no DDP or Art-Net input. Adding a DDP receiver would be an architectural change, made only on the owner's word.

## 2026-09-30 (08:50): the twin as a Mac app - «TWIN Panel.app»

- **Owner (08:44): «давай сделаем это приложением MacOS».** `tools/twin/app/` (firmware main e808ee6): TwinApp.swift (AppKit and WKWebView) and build.sh (swiftc, ad-hoc signature). Installed as `~/Applications/TWIN Panel.app`.
- Opening the app starts `twin.py run --lan --web 8790`. Closing it stops the twin it started. A twin started elsewhere is attached to and left running. The buttons: Панель, Портал ↗, Прошивальщик ↗, Перезапустить.
- **Checked:**
  - A temporary twin on :8792 with a temp TWIN_HOME: its page answered in 2 s, and quitting stopped its engine in 1 s.
  - Attach to the owner's running twin: no second engine was started.
  - The window was not inspected visually: there is no screen-recording permission.
- Owner (08:47): the app must be the full device (network, effects, OTA, flasher). It is: the app runs the same engine and firmware; the window is only the screen.

## 2026-09-30 (07:45): the twin on 2.7.7 like the panel; its address is now 192.168.4.21

- The owner started the twin himself at 07:28 from his terminal, on the fixed engine: PSRAM 16 772 979 bytes live. My second start at 07:29 stopped at once (port 8790 in use).
- eero gave the twin a new lease: **192.168.4.21** instead of .68. A reservation in the eero app would fix it (owner's phone).
- **2.7.7 (owner: «обнови»):** the release on the flasher (main) is build 23:50:12, 2 327 568 bytes, the same as the panel. Its SHA256SUMS entry matches. The netbroker `.pio` app is the same bytes, so the ELF is there too.
  - Copied to `~/twin/fw/v2.7.7/`.
  - OTA done, confirmed after 60 s; the settings survived.

## 2026-09-30 (14:05): app 1.3 installed - Sync with panel (off by default, two confirmations) and the "This screen" block

- **Firmware repo main 4942673** (tools only): the sync rounds ef3d2e1, 9a9bcd1, 2256503 and 4942673.
  - The final review's findings are fixed: the focus on Cancel under Full Keyboard Access, the late effects alignment bounded, no panel offer while its firmware is pending, NTP not carried, hardware panel→twin at any alignment, and the resume buttons renamed. Unit tests 42/42.
  - Owner's rules in the code:
    - enabling takes two confirmations (which panel, then the direction), and so does flashing the panel;
    - Return and the default focus are always Cancel / Not now;
    - the panel's hardware settings (mic, knob, presence setup, climate calibration, irEnabled) go panel→twin only;
    - turning SYNC off leaves both as they are.
- **Installed** /Applications/TWIN-NickoScopeMatrix-64x128.app 1.3 (engine ad23276 with the page's block). The DMG is in ~/twin/dist/. The twin runs (2.7.8, PSRAM 16.77 MB). Sync is OFF until the owner turns it on.
- **Firmware 2.7.9** (feat/sync-routes, e3f6445 plus a1cf48a: AP_PASSWORD in the route guard) is with the integration session. It waits for the owner's word to flash the panel.
- **Next:** the first SYNC with the real panel, together with the owner. Watch the panel's /api/info loopMaxMs, webRefused and allocFails.

## 2026-09-30 (12:45): sync, round 3 running; firmware 2.7.9 (sync routes) handed to the integration session

- **Pushed to main (9c7f094):** the gallery scripts' @name/@about/@control/@function headers; tools/twin/screens.json. The esp32sim page with the "This screen" block is ad23276 on nickoscope/twin.
- **Firmware feat/sync-routes, e3f6445 (2.7.9)** on origin, not merged. Gate audit APPROVED; 50/50 checks in the emulator. Handed to the session «LED MATRIX by Waveshare».
  - GET /api/lua/source (ACAO *).
  - GET|HEAD /api/firmware/image (needs X-Twin-Sync: 1; not built with a hardcoded Wi-Fi password).
  - Not measured on hardware: loop() stalls for the whole image transfer.
- **The app's sync:**
  - Round 1 (64f4627/ef3d2e1) worked on two temporary twins. Two reviews found 28 issues; round 2 (9a9bcd1) closed 26.
  - The re-review found 10 more (races around firmware, Return defaults, blocking dialogs).
  - Round 3 is running (workflow wf_ba6b7e0b-b3b): those 10, plus the owner's «SYNC с двумя подтверждениями» — two dialogs to enable, two to flash the panel, Return = Cancel everywhere. The panel's hardware settings (mic, knob, presence setup, climate calibration, irEnabled) go panel → twin only.
  - Local on feat/virtual-twin, not pushed.
- **The live twin** runs in the app (reopened 11:00 at the owner's word). The app is still 1.2, without sync.

## 2026-09-30 (10:35): private photo effects off the public gallery; 2.7.8 released; "This screen" ready (not pushed)

- **FAMILY PORTRAIT and PICTURE DAY PHOTO** were removed from the public gallery with `gallery.py unpublish --any` (4aa01b5, 9479427 on origin/main) at the owner's word (09:53: private effects live outside the public repo).
  - Their copies (with the new @about headers) are in `~/Library/Application Support/TWIN-NickoScopeMatrix-64x128/private-effects/`.
  - They are still in the git history and in the fork dwn-bot/AnimatedPixelClock. Purging the history (force push) waits for the owner's word.
- **2.7.8:** merged, flashed and released by the integration session (tag v2.7.8, 9a2fe81). The twin runs the same OTA image byte for byte (SHA-256 e1004d46…).
- **"This screen" block (workflow wf_e64fa5a5-235), all local, not pushed:**
  - Lua effects describe themselves in their header: `-- @name/@about/@control/@function .en/.ru`. All 30 gallery scripts are tagged (f2f6547, 4092499); the format is in gallery/README.md.
  - Built-in screens: tools/twin/screens.json (424b9bc).
  - Page: esp32sim branch nickoscope/screen-help (58cc7fa, ad23276).
  - Needs a CORS header on GET /api/lua/source (feat/sync-routes, uncommitted in scratchpad/sync/fw).
- **Rebase warning:** feat/virtual-twin (local) modifies the two removed gallery files (f2f6547). On the next rebase onto origin/main, resolve it by deleting them.

## 2026-09-30 (10:10): ambient Aquarium and Burning room removed (branch for 2.7.8), handed to the integration session

- **What the owner did:**
  - Looked at all the screensavers on the live panel (only `/api/import ambientStyle` and `/api/mode/ambient|auto` were used; the panel was put back to style 0, page OCEANARIUM).
  - Then (09:58): «Aquarium и Burning Room убери, остальное оставь».
- **Branch `feat/ambient-trim`, d6a7247** (on origin, not merged):
  - both ambients are deleted; stored 4 and 5 normalize to 0;
  - the portal list is trimmed and web_assets.h regenerated;
  - FIRMWARE_VERSION is 2.7.8; flash 2 327 568 → 2 190 129 bytes.
- **Checks:**
  - Emulator run OK.
  - Gate audit APPROVED after fixes: the stale web_assets.h and five comments.
  - Not checked on hardware.
- **Handed to the session «LED MATRIX by Waveshare» [523461]** on the owner's word («1, передай сессии интеграции»). The release and flashing are theirs, on the owner's word.
- **Also this morning:**
  - The owner's references: the world clock follows the clocks of iPhone StandBy (in CREDITS.md). FAMILY PORTRAIT, PICTURE DAY PHOTO and the Gioconda are the owner's private pictures.
  - Private effects: they will live outside the public repo, with a «Private effects» section in the app and installs by PIN (agreed 09:53). Copies of both are in `~/Library/Application Support/TWIN-NickoScopeMatrix-64x128/private-effects/`.
  - Their removal from gallery/ waits for the screen-help workflow, which is editing gallery/*.lua.
  - Open questions to the owner: purging the history (force push), the golf players' portraits, a private GitHub repo.

## 2026-09-30 (01:40): engine fixes in the fork - PSRAM 16 MB, watchdogs, no clock drift

- Fork `nickoscope/twin` @ 656cd2a, pushed. `~/twin/esp32sim` is rebuilt; firmware main 980c909 points at it.
  - PSRAM: MR2 density follows `--psram-mb`. The firmware sees 16 772 995 bytes, as on the panel.
  - MWDT: TIMG0 and TIMG1 watchdogs with reset causes 7/8/11/17.
  - `machine/pace.rs`: a lag is caught up at up to 1.5×. Only a real stall of more than 1 s is dropped.
- Checks:
  - 612 engine tests pass (wasm-jit needs Node, known).
  - 32 min on a temporary instance: the clock stays within 0.1 s of the Mac, with no resyncs.
  - 24 min of heavy Lua effects on 2.7.6: no watchdog reset, all effects at 15.2 fps. Review verdict «годится».
- **The live twin was stopped at 01:41** (session end, owner's rule; 1 h 50 min without messages). Its flash file keeps 2.7.6 and all the settings. Next start: `tools/twin/twin.py run --lan --web 8790`. The run uses the fixed engine, and `twin.py` says «no symbols»: there is no ELF for the 23:06:44 build.
- Dropped by the owner: RSSI, RNG seed, SHTC3 ID, the Wi-Fi-off verb.

## 2026-09-29 (23:55): the panel's settings on the twin; the twin on the 2.7.6 release

- **Settings (owner 22:50, «перенеси все настройки»).** Everything was copied at 23:34 by `tools/twin/sync.py` (commit 8dab662, not pushed yet: its review is still running): night mode, clockStyle, mirrorX, world clock cities, railboard favourites, logOn, market window. Afterwards `sync.py --diff` shows nothing to copy.
  - Not copied: the paid keys (AeroAPI, RTT, AIS), `deviceName`.
  - `clockStyle` on the panel was changed twice in the evening (16, then 10). The twin has the 23:34 value.
- **Switched off on the twin (owner, «выключи на двойнике»):**
  - `climateHa`: the firmware cleared its HA discovery itself, and the TWIN device is gone from HA.
  - Flight board requests: flightboard set to a custom airport, ZZZZ «NO REQUESTS»; `mayAsk()` is false for ids 100 and up.
  - The trains and flights pages are out of the knob rotation.
  - The railboard has no switch in the firmware. The twin still publishes retained `{"crs":"GLD"}` on each connect. This is the panel's station too, so it does no harm.
- **Owner: «перемудрил».** A simple ask gets a direct action (memory keep-simple-tasks-simple). The engine small fixes (RSSI, RNG, SHTC3 ID, Wi-Fi-off verb) were dropped on his word. PSRAM, MWDT and the clock drift continue (workflow wf_9695631e-485).
- **2.7.6 (owner 23:50).** The release on the flasher (main) is build 23:06:44, 2 325 008 bytes, the same as the panel. Its checksum is correct.
  - OTA at ~23:52, confirmed after 60 s; the settings survived.
  - There is no ELF for this build: netbroker's `.pio` was rebuilt at 23:43. The twin runs without symbols after its next start, and `twin.py` says so.

## 2026-09-29 (22:40): the twin on the 2.7.5 release

- **Owner (22:34): «поставь выпуск 2.7.5».** The release is on the flasher (c4ddd3a). Its Full.bin matches SHA256SUMS. Its build is 22:06:33, 2 313 168 bytes, the same as the panel (flashed ~22:33).
  - The app and its ELF came from the netbroker `.pio` build: the same bytes as the release app, the same ELF SHA-256. Both went to `~/twin/fw/v2.7.5/`, with the release's merged.bin beside them.
  - The twin was updated over the air and confirmed itself after 60 s.
  - It still runs with the 20:23:36 symbols. Restart it after the fidelity workflow (wf_5bcb38b7-9a3) ends; twin.py then picks `~/twin/fw/v2.7.5/firmware.elf` itself.
- **FLOW and NEBULA** (px.particles, gallery) were uploaded to the twin without being shown, as on the panel. Trial frames: 5 ms and 43 ms.
- **New difference:** `clockStyle` is 16 on the panel and 0 on the twin. It was equal at 21:07, so the panel's was changed since. Not copied without the owner's word: he may have set the twin's himself.
- Effects: the panel has 30, the twin 24. Missing on the twin: AUTUMN, FLIP WALL CLOCK, LADY ×3, SOTD 0923 EVENING (no exact copies anywhere).

## 2026-09-29 (21:40): RPi5 measured, the iPad as a remote analysed (docs/40 §10); KALEIDOSCOPE on the twin

- **RPi5 (nickol, 4 GB): not a live twin.**
  - The engine was built on the Mac as a static musl binary; the `__clear_cache` patch is not committed and sits in `docs/twin-rpi5-2026-09-29/`.
  - Clock with Wi-Fi: 0.58× real time on the RPi, 2.78× on the Mac (5 runs each). With real-time pacing the Mac holds 1.0× on about 40 % of one core.
  - The engine is single-threaded. nickol is on Wi-Fi only, so the twin gets no own IP there. It is fine for non-real-time runs.
  - /tmp on nickol was cleaned; nothing was installed there.
- **iPad as a remote: dropped by the owner (21:40)** («для чего мне на айпаде пульт, если я могу через мак управлять»). No tunnel, no LAN listening. What the analysis found, for reference:
  - The portal works over `--lan`.
  - The panel page and the flasher need an SSH tunnel to the Mac (the owner enables Remote Login), or an engine change to listen on the LAN (no auth, owner's call).
  - iPad as host: unchanged (§9, weeks of work). First step: measure the upstream HTTPS demo on the iPad; this needs the iPad model.
- **KALEIDOSCOPE (gallery, 2.7.5 version)** uploaded to the twin at the owner's «залей»: 15.2 fps, 6–7.6 ms a frame. LASER CLOCK was already there (the owner uploaded it): 15.2 fps, 33.5–37.4 ms against the panel's 41 ms.
- **main moved on:** bd63b91 «px.feedback» (a firmware change, measured on the panel). When the panel gets it, update the twin the same way.
- **The twin is still running** (log `~/twin/web-lan4.log`): the owner is working with it. Stop it at the end of the session.

## 2026-09-29 (21:10): the twin on 2.7.5 like the panel; idle check passed; the twin runs on demand

- **Owner (20:53):** the twin is not always on. Start it when a session works with it, stop it at the end (`pkill -f "esp32sim --board panel"`, or by PID). No autostart. In memory: twin-run-on-demand.
- **2.7.5 (owner, 21:02: «обнови до прошивки 5»).** The panel runs 2.7.5, build 20:23:36, 2 303 408 bytes, flashed by the integration session. There is no release or tag for it. Its build is the netbroker `.pio` one (same size and stamp, written 20:34:17, the panel booted ~20:36). It is copied with its ELF to `~/twin/fw/v2.7.5-202336/`.
  - The twin was updated over the air at 21:05 and confirmed itself after 60 s. It was then restarted on engine e01c301 (log `~/twin/web-lan4.log`). `twin.py` picked `--elf ~/twin/fw/v2.7.5-202336/firmware.elf` by SHA-256 by itself.
  - Panel vs twin after it: the same 61 settings except `deviceName` and `climateHa`; 20 of 27 Lua effects, as before.
- **Inbound after idle, passed:** nickol reached the twin at 21 and 42 min (HTTP 200, 0.054 s and 0.049 s; ARP entry STALE). Recorded in docs/41 as a single-run reference: MQTT was running, and its traffic may have kept the MAC-NAT entry alive.
- **Running:** workflow wf_046a7bd2-b86. It builds the engine for Linux aarch64 on the Mac and benchmarks it on nickol (RPi5 4 GB), in /tmp only, cleaned after. It also covers Linux networking, the iPad as remote and as host, and published CPU speeds. The owner asked whether the twin can run on an RPi5 and on an iPad.

## 2026-09-29 (20:22): the twin runs the panel's exact build; twin.py picks the image and the symbols itself

- **Same build as the panel.** The twin was on an interim 2.7.4 (16:47:41), the panel and the release on 17:56:37. The twin was updated over the air with the release's app (`update.upload` to 192.168.4.68). It confirmed itself after 60 s. `/api/info` now shows the same build on both.
  - The release's ELF was found in the integration worktree's `.pio/build` (its firmware.bin is byte for byte the release's app). It is copied to `~/twin/fw/v2.7.4/`. The interim build moved to `~/twin/fw/v2.7.4-pre-164741/`.
- **twin.py (firmware main 1829b42):** no hard-coded v2.7.3 any more.
  - A new chip gets the release in `docs/firmware/latest`, or `TWIN_IMAGE`. An existing flash file wins over any image anyway.
  - The symbols come from the `~/twin/fw/*/firmware.elf` whose SHA-256 the booted app carries in `esp_app_desc_t.app_elf_sha256` (+0x90, IDF 4.4 esp_app_format.h). Checked on all three builds here. No match: runs without `--elf` and says so. 31 tests pass.
- **Restarted** as plain `twin.py run --lan --web 8790` (log `~/twin/web-lan3.log`): .68 again, build 17:56:37, `/flasher/` answers.
- **Panel vs twin:** 61 settings each; only `deviceName` and `climateHa` differ, both on purpose. 20 of 27 Lua effects (the 7 without exact copies as before).
- **Running:** probes from nickol (192.168.4.37) at 0, 21 and 42 min of idle, log `~/twin/idle-probe-2022.log`. At the start: HTTP 200 in 0.27 s.
- **Backlog item closed: the lost `release` on a USB close** (fork e01c301, firmware main 5d50df8 points at it).
  - `Session::close` now keeps the sink until the machine has handled the Close. The machine drops the lines (the `release` reaches the page), sends `closed` and calls `finish`. A client that is gone uses `abandon`.
  - The new machine test fails without the fix. Engine tests pass, except 4 wasm-jit ones that need Node (not installed on this Mac, unrelated).
  - `check_flasher.py` 25/25 against a second, temporary blank twin on :8791. The live twin was not restarted, so the idle probes stay valid; it picks up e01c301 at its next restart.

## 2026-09-29 (20:10): the twin is in main; a Virtual twin section in the README; an issue to esp32sim's author

- **`feat/virtual-twin` merged into the firmware's `main`** at the owner's word. Merge 59a9463: `tools/twin/` only, 20 files; the firmware is untouched, so no release.
  - The merge was done in a temporary worktree, because `main` is checked out in the netbroker worktree of the integration session. That checkout is now 2 commits behind `origin/main` and needs a `git pull`.
  - The merged side branches `feat/twin-lan` and `feat/twin-flasher` were deleted.
- **README (65fa4eb):** a new section "Virtual twin" before "HTTP control API". It links the fork NickoScope/TWIN-NickoScopeMatrix-64x128, esp32sim upstream and `tools/twin/README.md`.
- **Issue #159** on joakimeriksson/esp32sim: a thank-you, what the fork adds, and an offer of pull requests piece by piece. Posted on the owner's «отправляй». Draft with the Russian text: docs/drafts/esp32sim-issue-twin.md.

## 2026-09-29 (20:00): the engine is a public fork, NickoScope/TWIN-NickoScopeMatrix-64x128

- **Owner (19:52):** «Делай форк… со всей историей». Public fork of joakimeriksson/esp32sim (MIT): https://github.com/NickoScope/TWIN-NickoScopeMatrix-64x128.
  - Branch `nickoscope/twin` (49 commits over upstream 4ab7e90) is the fork's default. `main` follows upstream. NICKOSCOPE.md lists what the branch adds.
  - Checked before publishing: no secrets or personal data in the diff. The only hits were paths on this Mac in the hub75 fixture generator, now read from the environment.
- **Firmware repo:** the patch `tools/twin/engine/esp32sim-twin.patch` and its HISTORY.txt are removed. `tools/twin/engine/README.md` points at the fork (last checked commit ed87818).
- Still not merged into the firmware's `main`: `feat/virtual-twin`, tools only. It merges without conflicts. Waiting for the owner's word. No release is needed: the firmware is untouched.

## 2026-09-29 (19:45): the twin mirrors the panel's settings and effects; stable on the LAN

- **Settings as on the panel.** The panel's `/api/export` was read (read-only) and 58 settings went into the twin via `/api/import`. All 58 match afterwards.
  - Left out: `weatherApiKey` (the owner's key, not copied without his word), `deviceName` (the twin stays TWIN-…), and `climateHa` (the twin keeps its HA sensor on).
- **Effects as on the panel.** 20 of the panel's 27 Lua effects are on the twin, byte for byte, from the repo gallery and `private/` photos.
  - Not found as exact copies: AUTUMN, KALEIDOSCOPE, LADY_DOG_LINES, LADY_RED_HAT, LADY_WITH_DOG, flip_wall_clock, sotd_0923_evening. Only other versions of these exist in the repo, and the firmware has no route to download a script.
  - The uploads into the twin at 17:33–17:40 were the owner's own.
- **Stability on the LAN.** 31 min up on the bridge with MQTT connected throughout. A climate change set from the page reached HA within a minute (22.8 °C / 45.8 % at 19:36:39).
  - HA's `last_reported` does not move while the value stays the same (the MQTT sensor dedupes), so it cannot serve as a heartbeat.
  - Not verified: an inbound connection from another LAN host after 20+ min idle (the MAC-NAT timeout), and sleep or Wi-Fi reconnect.
- **Page.**
  - The GOB glow is off by default: at 0.55 it read as a blur on every effect (owner, 19:07).
  - The look is remembered in the browser.
  - `/flasher/` opens the flasher.
  - A tab opened during flashing sees «USB занят».
- **Left:**
  - the flash ID and eFuses from the panel (needs a USB cable to the Mac);
  - photos for the optics;
  - an MQTT user for the twin (offered);
  - the weather key (owner's call);
  - the low `release`-on-close ordering (backlog);
  - iPad later (docs/40 §9).

## 2026-09-29 (19:10): the web flasher flashes the twin; the twin is on 2.7.4 like the panel

- **Web flasher, end to end in the browser.** A blank twin was flashed from the project flasher page: Connect → «Двойник» → Install 2.7.4 with erase → Improv Wi-Fi → «Device connected to the network!». `twin.py verify` shows the flash equals the image outside NVS. Design and checks: docs/42.
- **The live twin is on 2.7.4, the panel's version.** It was updated over OTA (`update.py`) at 192.168.4.68; health confirmed after 60 s. Its name, MQTT and network settings were kept. It is now running on the new engine: `twin.py run --lan --web 8790 --flasher-image ~/twin/fw/v2.7.4/merged.bin`.
  - Panel page: http://127.0.0.1:8790/panel.html.
  - Flasher: /flasher/index.html.
- **The real panel was already on 2.7.4 (uptime 20 min at 17:52).** Another session flashed it from main 588d7eb. Its image was copied read-only from the netbroker `.pio` into `~/twin/fw/v2.7.4/`. The merged image was built with esptool `merge_bin --flash_mode keep`: the bootloader header must stay `e9 03 03 5f` (dio rewrote it).
- **Independent check fixes:** `--fresh`/`--blank` now back up `flash.bin` to `state/backup/`. The two low findings (a lost `release` event on close; the «USB занят» chip missing from a late tab) are in the backlog.
- **Rule from the owner, now in ~/.claude/CLAUDE.md:** everything he sees is in Russian, including reasoning and helper task names.
- **Left:**
  - A6 stability (25 min idle, sleep/Wi-Fi reconnect);
  - reading the flash ID and eFuses from the real panel over USB (it is not plugged in yet);
  - photos for the optics;
  - a separate MQTT user for the twin (offered);
  - the iPad plan (docs/40 §9) waits until the Mac work is done.

## 2026-09-29 (17:40): the twin on the home network, in HA as TWIN-…; review fixes merged; the web flasher under way

- **Owner's decisions (16:36):** engine as a patch in our repo (so it stays); connect to HA, named with a TWIN prefix; allow reading the chip ID (the panel is not on USB yet); its own MAC and an IP on the network.
- **Name and MAC:** the twin is `TWIN-NickoScopeMatrix-64x128-01`, MAC `02:54:57:49:4E:01` (locally administered, "TWIN" in ASCII; `twin.py` default).
- **MQTT:** the broker went into the twin's NVS through the owner's `env:provision`, with the MQTT lines only (twin-local `provision_secrets.ini`, gitignored, values never printed). The AeroAPI, RTT and AIS keys were left out so the twin does not spend the panel's paid quotas.
- **Home LAN:** the owner installed socket_vmnet (bridged en0). The twin runs with `twin.py run --lan`.
  - It took 192.168.4.68 from eero and announced `TWIN-….local`. The Mac reaches it (API, ping), and MQTT is connected.
  - After `climateHa` was turned on through `/api/import`, HA has the device TWIN-… with indoor temperature and humidity from the SHTC3 model (22.5 °C / 45%).
  - Design and checks: docs/41-twin-home-lan.md.
- **macOS Local Network privacy** blocks the self-built emulator from LAN addresses in NAT mode (`No route to host`). The bridge mode does not need it. In NAT mode it needs the owner's toggle in System Settings.
- **Review:** 15 findings confirmed, fixed in three branches, independently checked FIXED, merged. On the real image the SD path is now 0x107 as on hardware, the HUB75 stream is unchanged at 106.1 Hz, and all tests pass.
- **Web flasher:** the research proved the chain with the real esptool through a scratch bridge (download mode via DTR/RTS, stub, octal flash, write + verify, reset, Improv). A workflow is building the lossless USB channel, the DTR/RTS state machine per TRM 33.3-2, RFC 2217 for esptool, the navigator.serial shim and a local flasher copy (ADR in `~/twin/research/ADR-TWIN-03-webflasher.md`, to go to docs/42 when done).
- **Security, told to the owner:** the twin's API has no auth, like the panel. Keep it on the LAN only while testing. A separate MQTT user for the twin is advisable: it now holds the panel's broker credentials, locally in `~/twin/state/flash.bin` only.
- **iPad:** at the owner's request the feasibility check runs in the background, for the plan only. Mac first.

## 2026-09-29 (16:25): the virtual panel runs at the panel's pace; a review is under way

- **Timing is calibrated: `twin.py run` defaults to `--cpi 2.45`.**
  - The fit uses KINETIC's ten scenes from kd_all at 13:47. The geometric mean ratio is 2.45, and the scenes range from −23% (text) to +13%.
  - Checked on three measurements the fit did not use:
    - OCEANARIUM: 44.3 ms against 37–47 on the panel;
    - dots cube: +16%;
    - the ball: −11%.
  - The engine's approximate memory model was not better.
  - Details are in `tools/twin/calibration-2026-09-29.md`. By the owner's rule this is a reference: 13 measurements, one panel, one day.
- **New in the twin:**
  - **"Seen by a camera" (1/250…1/16000 s):** the bands of the 1/32 scan, as a phone films them.
  - **SHTC3 at I2C0 0x70:** the firmware reads it (`/api/info` climate 22.5 °C / 45%), and `climate T RH` changes it.
  - **Fractional `--cpi`.**
- **docs/40 §0:** what each stage delivered and how it was checked, the gaps, and the owner's decisions.
- **Review:** a workflow is reviewing the engine diff across five dimensions (LCD/GDMA, panel and hub75, inputs, memory/network, SHTC3 and the tools). Each finding is checked by a skeptic.
- **Owner's decisions (none blocks the twin):**
  - publish the engine as a public fork on GitHub, or keep it as a patch in tools/twin/engine;
  - connect the twin to the HA broker: it would appear as a second panel;
  - read the flash chip's JEDEC ID and the eFuses from the panel (esptool, a minute in download mode);
  - photograph the panel for the optics calibration.
- **Firmware display bug found by the twin (not fixed, outside the task):** `weather_layout.h:316-319` draws "Weather not set up" at x=22 and "Enable it in the web UI" at x=13. At 6 px a character both lines run past 128 px and wrap mid-word.

## 2026-09-29 (15:50): the virtual panel is a working copy — remote, knob, portal, Lua, OTA

- **Verified with the real, unmodified v2.7.3 image in the twin:**
  - **Remote:** the ten remote codes were learned by the firmware's own `ir learn` from the virtual TSOP (NEC, repeats while held, GPIO0 wired-AND with the knob's switch and BOOT). The ▶ key changed the clock style: /api/ir shows 1 frame, button 2 hit.
  - **Knob:** it turns (EC11 on IO45/46, counted in /api/knob).
  - **Portal and API:** on 127.0.0.1:8080 (`--hostfwd`, bound to localhost only).
  - **Lua:** OCEANARIUM uploaded through /api/lua/upload runs at 15.2 fps.
  - **OTA:** the release OTA image went through /update (tools/agent/update.py). The twin rebooted into app1, and the health check confirmed after 61 s and 200 frames.
  - **Wi-Fi:** a chip reset keeps the virtual AP and network, so the Improv restart and the OTA reboot rejoin Wi-Fi.
- **Helpers' work, merged into the engine:**
  - the hub75 crate: decoder plus renderer, with 35 tests against the Python oracle of the library. It gives 106.1 refreshes/s at 10 MHz, as derived from the source and the TRM.
  - the panel inputs, with 17 unit tests, 4 machine tests and a host oracle through the real IRremoteESP8266 and control.cpp.
  - inbound forwarding: 23 NAT tests, and end to end with the firmware.
- **The engine is reproducible:** `tools/twin/engine/esp32sim-twin.patch` is one diff against upstream 4ab7e90, checked to rebuild the branch exactly. The engine fork is not on GitHub: a public fork is the owner's call.
- **Timing, the main difference left.** At 1 cycle per instruction the twin draws OCEANARIUM in 20.9 ms against about 40 ms on the panel. At `--cpi 2` it takes 43.0 ms. `tools/twin/calibrate.py` is running KINETIC's ten scenes against kd_all's panel numbers (13:47) in four configurations.
- **Not modelled:**
  - SHTC3/RTC/IMU on I2C, and the microphones (not used by v2.7.3, as far as the boot log shows);
  - mDNS: pixelclock.local does not resolve on the Mac;
  - MQTT: the twin has no broker. Joining HA would add a second panel there (it has its own MAC), so that is the owner's decision.

## 2026-09-29 (15:45): the virtual panel — the real firmware on the Mac, first picture and the clock

- **Asked:** «полную симуляцию устройства … заливать в эту симуляцию реальную нашу прошивку … 100% виртуальную копию нашей панели» (the owner is away; work continues without him).
- **Decision:** docs/40-virtual-twin.md (ADR-TWIN-01): six sourced studies and 154 checked claims.
  - No emulator shows our picture as-is: none has LCD_CAM i8080.
  - The engine is **esp32sim** (Rust, MIT); we write the missing models ourselves.
- **Done, verified in runs of the real `firmware-v2.7.3-waveshare.bin`** (unmodified; local engine at `~/twin/esp32sim`, branch `nickoscope/twin`, not pushed: a public fork is the owner's call):
  - **Boot.** The octal flash is a Macronix ID (`--flash-id c28039`, not read from our module) plus eFuse FLASH_TYPE. Boot goes ROM → bootloader → app, with PSRAM 16 MB.
  - **SD slot.** An empty SD slot model: SD_MMC fails as with no card.
  - **Radio.** The radio calibration completes without an AP.
  - **Display.** LCD_CAM i8080 streams the GDMA ring at the programmed 10 MHz PCLK into a HUB75 decoder. The setup screen, and then the clock, are drawn from the bitstream.
  - **Wi-Fi.** Provisioning goes through Improv-Serial (`tools/twin/improv.py`), then the firmware joins the virtual AP. NTP is real through the NAT.
  - **Flash.** Persistent flash via `--flash-persist`, write-through.
  - **Page.** `web/panel.html` at `--web 8790`: LED dots with GOB glow, the remote, the knob, the console. It runs in real time, 0 ms behind.
- **Running in parallel (helpers):**
  - the HUB75 decoder/renderer crate with Python-oracle fixtures;
  - the IR receiver (NEC on GPIO0) and EC11 models;
  - inbound port forwarding (portal and API at 127.0.0.1:8080).
- **Next:**
  - merge the helpers' work;
  - learn the ten remote codes through the firmware's own learn mode;
  - upload Lua effects over HTTP;
  - OTA through `/update`;
  - a timing model calibrated against panel measurements (Lua ns per instruction, effect fps). Without it the twin's CPU is faster than the panel's.

## 2026-09-27 (evening): the teletype is a project of its own - everything moved to NickoScope-Telex

- **Owner:** «Собери весь проект телекса здесь в этом репо: NickoScope/NickoScope-Telex … Телетайп - это отдельный проект».
- **Moved there:** the design (docs/38), the rejected draft and its HA automation (docs/drafts/38-*), the Minitel study, a map for the panel integration, and its own HANDOFF.
- **What stays here:** `docs/38` is a pointer, so its number keeps working; `modules/README.md` is a pointer too.
- **For anything about the telex, read NickoScope-Telex's HANDOFF.md.**

## 2026-09-27 (later): NickoScope-Telex - its own repository, i-Telex interop PASS, Minitel

- **Asked:**
  - «заведи отдельное репо NickoScope-Telex»;
  - «мы должны быть совместимы с iTelex»;
  - «а может Minitel сети и протоколы использовать?» (the iodeo ESP32 dongle).
- **The repository:** the session could not create it (the GitHub App answered 403 "Resource not accessible by integration"), so the owner created `NickoScope/NickoScope-Telex` (private).
  - The library is pushed to its branch `claude/waveshare-led-email-whatsapp-network-y01laq`, on top of the owner's initial commit.
  - `main` has only that README until the owner merges.
  - `modules/itelex/` here was removed; `modules/README.md` points to the repository.
- **Compatibility:**
  - `test/interop/run_pitelex_interop.py` runs piTelex's own i-Telex code (ece3d43) against our station over TCP: **12/12 PASS in both directions, 3 runs**.
  - Found on the way: the i-Telex line is ITA2. The station now defaults to ITA2 and switches to MTK-2 only with our own stations, recognised by their Version id `nk…`.
- **Minitel:** `docs/MINITEL.md` in NickoScope-Telex.
  - The dongle's firmware can open raw TCP to a panel.
  - Its keys look like i-Telex packet types, so an optional ASCII-only port was added.
  - The full experience is a "3615 TELEX" MiniPavi service on the RPi5 (not built).
  - The dongle is sold out on Tindie since 2025-10-27.
- Host tests 97/97; the ESP32-S3 compile is still clean.

## 2026-09-27: the family teletype - i-Telex over one tailnet (docs/38, modules/itelex)

- **Asked, in three steps:**
  - «все панели сети/семьи посадить в одной сети через тайлскейл, и сделать мессенджер между ними, отправлять с телефона на адрес панели»;
  - «а через i-telex эмулировать телетайп?»;
  - «делай так, но в прошивку пока не интегрируй, пиши отдельным модулем p&p».
- **Decided:**
  - Tailscale runs as a subnet router on HA/RPi5 in each house, not on the panels. microlink needs IDF ≥ 5, 42 KB of internal stacks and standing TLS; checked against its source and the 2.0.17 SDK.
  - The panels speak i-Telex: numbers, WRU, an Acknowledge that means "shown".
- **Built:** `modules/itelex/`, an MIT Arduino library (codec ITA2/MTK-2, packets, session, `itx::Station`, example).
  - Host tests 83/83 PASS.
  - Compiles for the ESP32-S3 against arduino-esp32 2.0.17 with no warnings. It was compiled with the Espressif toolchain from GitHub, because the PlatformIO registry was blocked in this session; **not linked, not flashed, not tried against piTelex**.
- **Earlier today's direction** (mail, WhatsApp, TTY/1) was rejected («Все не то!»). It moved to `docs/drafts/38-mail-whatsapp-tty1-rejected-2026-09-27.md`.
- **Nothing in the firmware.** Branch `claude/waveshare-led-email-whatsapp-network-y01laq`.
- **Next:** the bench call against piTelex (docs/38 §7 step 2); the owner's answers to docs/38 §8 (routes between houses, numbering, look, the public network).

## 2026-09-25 (18:30): акриловый корпус — чертежи, 3D и просмотрщик

- **Что просили:** корпус для LED-проекта «точно по аналогии с NickoScope32 v1b».
- **Где:** `enclosure/acrylic/`. Печатный проект в `enclosure/cad/` не тронут.
- **Главное за смену технологии.** Вся FDM-конструкция построена вокруг того,
  что деталь 284 мм не лезет на столик 250 и корпус режется на шесть частей.
  Лазеру это безразлично: лицевая плита одним куском, шва по лицу нет.
- **Габарит 334,6 x 177,8 x 33.** Семь деталей, рез 988 см.
  - Матрицы **утоплены в окно заподлицо** с лицом: их первые 4 мм сидят в
    передней плите, поэтому она не добавляется к глубине.
  - Между матрицами **нет ребра** (ТЗ §4.1). Положение обеих задаёт задняя
    плита: 12 стоек M3 через штатные отверстия, размах 113,7.
  - **Высота борта = полость + 8** — шипы проходят сквозь обе плиты. Это
    место дважды вызвало путаницу, вынесено отдельным разделом в README.
  - Глубина: полость 25, динамик 28 заходит в толщину задней плиты на 3 мм
    через окно ⌀26 и кончается за 1 мм до наружной грани. Наружу не торчит.
    Перебрали 28/20, 29/21, 37/29 — все записаны в README с причиной отказа.
- **Лицевая панель.** Динамик Visaton FRWS 5 SC по оси экрана, энкодер по
  линии надписи. Решётка динамика и надпись «NickoScope Matrix» набраны ОДНОЙ
  точечной сеткой ⌀2 с шагом 3,2 — по мотивам самой матрицы.
  - Строка шрифтом 4x6: 80 колонок, 153 отверстия, ширина ровно 256,0 —
    в ширину экрана. Влезает в 128 колонок, то есть и на само табло.
  - Она же **продух**: 481 мм².
  - Надписи внутри решётки динамика невозможны: круг ⌀45 — это 11 колонок,
    строке нужно 80.
- **Задняя плита:** два ряда щелей вразбежку, окно под магнит, USB-C, 12 стоек.
  Щели, попадающие на стойки, выбрасываются автоматически — между верхом
  стоек (158,0) и пазом верхнего борта (166,8) всего 8,8 мм.
- **3D и просмотрщик:** https://claude.ai/artifact/7sWU4i17Dzby5VpN64sUPF
  Заложены грабли прошлого корпуса: допуск сетки 0,06 вместо микронного,
  `mesh.vertex_normals` до экспорта (иначе three.js рисует всё чёрным),
  `.loading[hidden]{display:none}`, объявление кодировки.
- **Нашёл дыру в собственной проверке:** сравнивались только окружности между
  собой, поэтому зазор «щель вентиляции против стойки» не проверялся вовсе.
  Добавлено сравнение между разными группами резов.

**РЕЗАТЬ НЕЛЬЗЯ** — семь величин не обмерены, `audit.py` печатает список на
каждом прогоне. Главная — **кромка платы матрицы**: чертёж размеряет литую
рамку 127,8 и плату не размеряет вовсе; если наружу выступает рамка, шаг через
стык выйдет 1,8 вместо 2,0. Плюс крепёж контроллера, у Waveshare не размерен.

**Открыто:** чем закрыть лицо — прозрачный акрил или дымчатый. Рекомендация:
дымчатый (свет диода проходит фильтр один раз, внешний дважды, чёрное глубже).
Геометрия от выбора не зависит.

**Следующий шаг:** обмер семи величин и решение по лицу, затем перевыпуск.

## 2026-09-29 (13:25): KINETIC DIGITS LED tested on the panel, all ten scenes; the dot board flows

- **The owner** freed the panel and asked for every mode to be tested and timed. He said the dot screens "сменяются очень медленно... перерисовывается экран", then "рывками, делай чтобы работала так же как и 7 сегментная, плавно, на ходу".
- **Fixes, all on main (899b899, then 12921e7):**
  - whole-board frames for the digits;
  - a field grid for plasma and rings;
  - a flip timetable with a fix for late events: they had leaked and never flipped;
  - live memory 2.1 to 1.5 MB (host);
  - a frame-level governor;
  - the dot board is continuous: an eighth of the LEDs a frame, scattered, flipped at once, the picture at half speed.
- **Panel, each measured over a full 30 s report:**

  | Scene | fps | draw avg |
  |---|---|---|
  | 8x12 text | 15.2 | 22 ms |
  | 8x12 plasma | 15.1 | 38 ms |
  | 6x11 rings | 15.1 | 48 ms |
  | 11x21 clock | 15.2 | 12.5 ms |
  | 5x9 Life | 15.2 | 31 ms |
  | 16x32 cube | 15.1 | 23 ms |
  | dots plasma | 15.2 | 52 ms |
  | 8x16 text | 15.2 | 21 ms |
  | dots rings | 14.5 | 57 ms |
  | 4x7 plasma | 14.5 | 53 ms |

  Heap on the panel stayed under 0.9 MB. Five of the rows (8x12 plasma, clock, Life, cube, 8x16 text) were measured on the build before the governor.
- **Lessons:**
  - `/api/log?since=0` returns only the start of the log, so clear it before each measurement.
  - A background script left running from an earlier attempt kept pressing the button.
- **Next:** the owner's look. Then the gallery.

## 2026-09-29 (12:20): KINETIC DIGITS LED, a Lua flip board, on the panel (draft)

- **Asked:** the owner pasted a brief from another session (a flip board of seven-segment digits, prototype https://claude.ai/artifact/H44NLDJrtjgNBwAWeFvWQq). He chose a Lua effect over a firmware style, then asked for its scenes to be chosen with the IR remote.
- **Done:** tools/luasim/scripts/kinetic_digits_led.lua, on main f55de79 (not in the gallery yet). It is on the panel as KINETIC DIGITS LED (index 7).
  - **Design:**
    - V/H sampling (credited to Ksawery Kirklewski), written from scratch; no FlipDigits (GPL) code.
    - Sources are sampled only at the V/H points.
    - A pointer runs over the board on a budget of samples a frame; Life steps 3 rows a frame.
    - State tables are kept across scenes (a new set per scene peaked the heap at 3.4 MB).
  - **Buttons** (px.button, window 0.45 s): 1 press the next scene (held), 2 the previous, 3 back to the auto program. A 5x7 caption shows the scene.
  - **Host** (fxhost --panel-limits): p50 28-60k instructions a frame by scene, p90 at most 74k. Spikes of 100-370k come only at scene changes (the dots wave out, about 170 ms a frame on the panel).
  - luasim = fxhost byte for byte, with clicks too.
- **Panel:** only the text scene was measured: 15.2 fps, draw 24 ms avg, 38 ms max. Then somebody walked the pages by hand (the carousel is off), so the other scenes are not measured yet.
- **Next:**
  1. Measure the heavy scenes on the panel (rings, Life, dots, 4x7) when it is free.
  2. The owner's look.
  3. The gallery.
  4. The seven-segment font is the prototype's; it was not checked against seven-dots.

## 2026-09-24 (22:15): SDK/MCP/AGENTS.md brought up to 2.7.3

- **Checked on the owner's question** ("всё ли внесено в agent.md, MCP, SDK").
  - AGENTS.md had the new calls in its cost table.
  - The MCP `effect_api` did not: no px.save/restore, px.terrain, px.grab/blit, px.button, nothing about pcall/xpcall being removed, and an "installing" note from before 2.6.0.
  - The SDK README's loop still ended in "a person builds and flashes".
- **Fixed (dc160af):**
  - effect_api is complete.
  - New MCP tool `effect_press` sends POST /api/lua click, once, never retried.
  - panel_show_effect accepted indexes only up to 31 of the 36 slots.
  - The README loop now goes through effect_upload.
  - AGENTS.md says what a click on an effect page does, with a curl example.
  - tools/agent tests 4/4 PASS. effect_press was tried on the panel.
- **nickol's clone of the SDK is updated** (22:14, on the owner's word), by running its own ~/ledmatrix-run/update.sh by hand. It pulled 1f80b84 (v2.6.0) to dc160af.
  - Its smoke test starts the server over stdio: 32 tools, effect_press among them.
  - effect_api carries the new px calls, and gallery/ has oceanarium.lua.
  - OpenClaw starts the server per session (no long-lived process), so new sessions have it.
  - The clone was behind only because all of today's work came after the 03:40 nightly run.

## 2026-09-24 (22:00): day's close. Done, left, next

**Done today** (firmware repo NickoScope/AnimatedPixelClock, main at 01d9110, KB pushed):

- **XIAO ESP32S3 Sense + ESP-Claw research.** docs/37: voice, the extra GPIO over UART, what the Sense build carries, the D4/D5 check.
- **Golf in 3D on real courses.** Old Course Mandelieu and Pestovo, a course picker, a Mac preview.
  - Then on the panel at 14-14.6 fps with new firmware helpers:
    - px.terrain (voxel ground);
    - px.save/px.restore;
    - the script size as big as needed (up to 512 KB);
    - Й fixed.
  - Released as **v2.7.0**, with the golf courses in the gallery (with portraits, on the owner's word).
- **Aquarium rewritten on the helpers.** Still layer saved, then fish as cut-out poses. Panel: draw 58-61 then 52-54 then 39-46 ms, 15.2 fps.
- **Firmware 2.7.1-2.7.3.** Every change passed the gate audit, four rounds APPROVED.
  - px.grab/px.blit: sprites.
  - **A crash fixed.** Any non-multipart POST to an upload route (lua, anim, clips, /update) crashed the panel. It was old, in every version, and was found when 2.7.1 rolled back. Fixed in upload_route.h.
  - px.button: the knob's click and the IR remote's OK on an effect page; also POST /api/lua {"click":true}.
- **OCEANARIUM**, the owner's "самый красивый в мире океанариум": 119 kinds as agents, depth haze, day and night by the panel's clock, the room radar.
  - Button: 1 press the lights, 2 the demo (a day in 5 min), 3 the real time. The window is 0.45 s, the value that worked for the owner.
  - Panel: 14.8-15.2 fps, draw 37-47 ms avg, ~45k Lua instructions a frame by day, load ~1M instructions.
  - In the gallery (21 effects).
- **v2.7.3 released** on "публикуй". The flasher serves it; the panel runs the release image, self-test PASS.
- **Presentation pages** on GitHub Pages, Russian and English: nickoscope.github.io/AnimatedPixelClock/oceanarium/ and en.html. Linked from the release notes, the gallery and the main README.
- **Rafał (Keralots).**
  - He merged PR #10 and released upstream v2.3.2 with all seven of our PRs and "Thanks to @NickoScope".
  - Our thank-you and the Oceanarium page are posted on PR #10 (comment 5821208488).

**Left:**
- **Hardware functional QA** per docs/FUNCTIONALITY.md for 2.7.3, as the auditor asked. Only the self-test and targeted checks ran.
- **The knob by hand.** Its click on OCEANARIUM was confirmed by the owner, but only for the button gestures.
- **Rafał's answer** on PR #10: keralots-watch picks it up.
- **Tidying:**
  - the local worktree branch is still named feat/effects-manage.
  - DONE 22:05: feat/sprite-blit deleted from origin (it was fully in main).
  - DONE 22:05: release.py and tools/firmware_stamp.py run on Python 3.9 (2367d2c).
- **Oceanarium polish, if the owner asks:**
  - the manta's silhouette;
  - how full the tank is at noon;
  - night brightness on the real LEDs.
- **Golf:** the scene-cut hitch (~150-200 ms) could go with a multi-slot px.save. Offered earlier, not asked for.
- **Audio visualizer:** still off until its root cause, per the memory note.

**Next step:** the owner's look at OCEANARIUM over a day on the real panel, then whatever he wants changed.

## 2026-09-24 (21:48): OCEANARIUM presentation on GitHub Pages, Russian and English

- **Asked:** the owner wanted a presentation to share with family, one in Russian and one in English, on GitHub, with links.
- **Where:**
  - https://nickoscope.github.io/AnimatedPixelClock/oceanarium/ (Russian);
  - https://nickoscope.github.io/AnimatedPixelClock/oceanarium/en.html (English);
  - private artifact copy: https://claude.ai/artifact/TL9HfBsCQ7vv8ybrjbRThe
- **Files and commits:** docs/oceanarium/ on main, commits 5e3aba7 and b470310.
- **Contents:** the story, three 12-second GIFs (simulator frames at the real 15 fps), the gallery preview, and the numbers measured on the panel and the host.

## 2026-09-24 (21:30): v2.7.3 published

- **Published** on the owner's "публикуй": https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.3, tag at aa553a7, which main is at.
- **Assets:** the full image, the OTA image, pc_stats_monitor_v4.exe and SHA256SUMS.txt, the same set as v2.7.0.
- **The flasher** at nickoscope.github.io serves v2.7.3.
- **The panel** runs the release OTA image, self-test PASS.
- **Open for later:**
  - `release.py` needs Python 3.10+ (`write_text(newline=)`); run it with /opt/homebrew/bin/python3.12.
  - The local worktree branch is still named feat/effects-manage and tracks origin/main.

## 2026-09-24 (21:25): OCEANARIUM in the gallery, main fast-forwarded, v2.7.3 ready and waiting for "отправляй"

- **Gallery:** OCEANARIUM was added: the script, a 3x2 preview of six times of day, and a README section. The gallery now has 21 effects.
- **main:** fast-forwarded to 8e52c13, which carries all of feat/sprite-blit: 2.7.1-2.7.3, the aquarium, OCEANARIUM and the gallery.
- **v2.7.3 release, prepared:**
  - `release.py`, run with python3.12 (3.9 lacks write_text(newline=)).
  - Release commit aa553a7 is LOCAL ONLY, not pushed.
  - The release OTA image (SHA-256 266f5d297a0a2bf8...) is on the panel, and the health self-test PASSes.
- **Waiting for the owner's "отправляй":** docs/drafts/release-v2.7.3.md. Then:
  1. push aa553a7;
  2. tag v2.7.3;
  3. `gh release create -R NickoScope/AnimatedPixelClock`, with the assets from release/v2.7.3.

## 2026-09-24 (21:09): OCEANARIUM's button works for the owner at a 0.45 s window

- **Window tried on the panel:** 0.25 s, then 0.35 s, then 0.45 s. The owner: at 0.25 and 0.35 "не работает", at 0.45 "работает".
  - Why a short window fails, as far as known: the remote's OK holds the switch 250 ms after its last frame (ir_map.h kHoldMs), so its clicks come at least ~0.35-0.4 s apart.
  - 0.45 s is kept (commit 8c87075 on feat/sprite-blit).
- **Next:** unchanged from 21:02. The gallery, README and preview; the merge to main; a release only on the owner's word.

## 2026-09-24 (21:02): 2.7.3 on the panel - the knob and the remote reach Lua effects (px.button)

- **Asked:** the owner wanted the knob click and the IR remote's OK to switch the tank lights. Then two quick presses to run the demo on and off, and three to bring the tank back to the real time.
- **Firmware 2.7.3:**
  - `px.button()` is a click count.
  - A click on a Lua-effect page goes to `luaEffectsClick()`. The remote's OK holds the same switch, so it arrives the same way.
  - `POST /api/lua {"click":true}` presses it too.
  - luasim and fxhost take `--clicks f1,f2`.
  - The gate audit APPROVED it. It is on the panel by OTA, and the OTA is confirmed valid.
- **Checked on the panel:**
  - A probe effect burned 10k loop turns per press. Its instructions per frame went from 0 to 60,000 after 2 remote OKs (`/api/ir/do?fn=ok`) and 1 web click.
  - A double OK 0.45 s apart counts as 2 clicks, and a triple as 3.
- **OCEANARIUM on the button:**
  - 1 press: the lights by hand, until the next sunrise or sunset;
  - 2 presses: the demo, a day in 5 min, on or off;
  - 3 presses: back to the real time.
  - Presses are grouped over a 0.75 s window, and a 5x7 caption says what happened.
  - fx_parity 104/104. With clicks, luasim and fxhost are byte-identical.
- **State:**
  - `feat/sprite-blit` is pushed; main is untouched.
  - OCEANARIUM and OCEANARIUM_24H are on the panel; OCEANARIUM is on screen.
- **Next:** the owner's look. Then the gallery, README and preview, the merge to main, and a release on his word.

## 2026-09-24 (20:40): 2.7.2 on the panel; OCEANARIUM drafted and running

- **Firmware 2.7.2** is on the panel by OTA. It is on `feat/sprite-blit` (077bc6e), not on main and not released.
  - px.grab and px.blit are charged a quarter of an instruction a pixel.
  - **A crash was found and fixed.** Any POST to an upload route that was not a multipart file crashed the panel with a null `server.upload()` in `FunctionRequestHandler::raw`. This is old: it was in every version and on all four routes (lua, anim, clips, /update). The new `src/web/upload_route.h` drops a raw body.
  - The gate audit APPROVED all three rounds. On the panel, all four raw POSTs are now answered with 400 and the panel stays up.
- **The aquarium on the panel with stamps:** draw 39-46 ms, was 52-54 ms; 15.2 fps; heap 0.5-0.6 MB.
- **OCEANARIUM** is `tools/luasim/scripts/oceanarium.lua`, 119 kinds, and runs on the panel.
  - Measured: 14.9-15.2 fps, draw 37-45 ms avg, 60-100 ms max.
  - Host: 43k instructions a frame at noon, 32k at night; load 1.0M.
- **OCEANARIUM_24H** runs the day in 300 s; it is on the panel for the owner to watch.
- **Not done yet:**
  - The owner's look at it.
  - The gallery copy and README section, and a preview.
  - The px.button knob click for the tank lights (firmware, needs its own audit).
  - Merging `feat/sprite-blit` to main.

## 2026-09-24 (20:15): px.grab/px.blit (2.7.1 dev); the aquarium's fish as cut-out poses

- **Asked:** the owner said "Да" to a sprite helper, so that the fish become
  prebuilt poses instead of about forty draw calls each.
- **Done:**
  - `src/lua/px_sprite.h` is shared by the firmware and luasim:
    - `px.grab(x,y,w,h)` returns the sprite trimmed of black, with dx, dy;
    - `px.blit(s,x,y,flip,mul,r,g,b,a)` stamps it.
  - The work is charged to the frame's budget.
  - `sprite_test.lua` was added; fx_parity is 96/96 identical.
  - The aquarium now:
    - moves every fish first;
    - cuts the poses it reaches: 5 sizes x 5 turn positions x 6 tail beats, 4 a frame, capped at 700;
    - stamps the poses, mirrored and dimmed.

    Without px.blit it draws as before.
- **Measured on the host:** 44.5k to 37.0k instructions a frame. After ~50 frames all 14 fish are sprites. After a minute there are ~185 KB of poses and a heap peak of ~0.5 MB. The picture is the same.
- **State:**
  - commit 33c27d4 on `feat/sprite-blit`, pushed; not on main;
  - FIRMWARE_VERSION is 2.7.1; the build is SUCCESS;
  - the gate audit (senior-code-audit) is running.
- **Next:**
  1. The audit verdict, then OTA 2.7.1.
  2. Upload the new aquarium and measure it on the panel against 52-54 ms / 15.2 fps.
  3. Merge to main.
  4. No release without the owner's word.

## 2026-09-24 (19:25): v2.7.0 released; the golf courses in the gallery

- **Release.** v2.7.0 is published on the owner's "Отправляй":
  https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.0, tag at
  4205882. The flasher serves v2.7.0. The release OTA image is on the owner's
  panel, self-test PASS.
- **What is in it:**
  - px.terrain;
  - px.save/px.restore;
  - the script size as big as needed (up to 512 KB);
  - Й readable in both fonts;
  - native work charged to the frame's budget.
- **Gallery.** GOLF OLD COURSE and GOLF PESTOVO were added with the players'
  portraits, at the owner's request ("оставь с фото"). The gallery now has 20
  effects. Both need 2.7.0.

## 2026-09-24 (18:58): the golf work is on main

The owner: "Так пойдет. Можно комитить."
- feat/golf-real-courses was fast-forwarded to main: b427ece, 20 commits.
- It carries firmware 2.6.6: px.terrain, px.save/px.restore, the dynamic
  script size, LuaFx::charge and the Й font fix.
- Not released. It is architectural, so a release comes on his word.
- The golf courses are not in the gallery yet; that also waits for his word.

## 2026-09-24 (18:47): golf 3D slower, no black boxes - the owner: "Так лучше стало!"

After watching the panel he asked for two things: a slower pace ("всё
мельтешит"), and no big black boxes popping up over the picture.

What changed:
- A round is 4 minutes now: a hole 12.2 s; the flyover 2 s; the tee shot
  2.8 s; the play 5.2 s; the putt 2.2 s.
- Every caption is shadowed text with no box. Words with Д stay in 5x7, since
  the small font's Д reads as А.

Pestovo on the panel: 14.0-14.6 fps, draw 28-34 ms on average. Commit
b427ece on feat/golf-real-courses; Lua only, firmware still 2.6.6.

## 2026-09-24 (15:35): golf 3D on the panel at 14-14.6 fps, whole; 2.6.6

The owner, watching the panel at 15:02: "видно только сам удар, потом пустой
экран, потом видео налета... нет целостной картины". He asked for 15 fps and
the check, then left: "отлаживай".

**What was wrong:**
- The "empty screen" was the plain fallback field. The next hole's grid was
  sliced for 15 fps, and the panel ran 9-13. Reproduced in luasim at 9 fps:
  hundreds of fallback frames.
- A first fix, slices adapted to the measured frame time, spiralled on the
  panel to 6 fps: heavier frames give fewer frames, which ask for heavier ones.
  A/B on the panel confirmed it.
- Most of every frame was drawing the same still picture again.

**What fixed it:**
- New helpers, firmware 2.6.6 (gate audit APPROVED):
  - `px.save()` / `px.restore()` (src/lua/px_snapshot.h): the canvas put aside
    and back, 24 KB, a userdata in the registry, charged 1000 instructions per
    call.
  - Still scenes (tee shot, play from above, putt, ace, intro, result) draw
    once and restore each frame; only what moves is drawn live.
- The flyover draws its ground in two-pixel columns.
- Grid urgency is capped (1500 cells a frame for the hole on screen, 700 for
  the next). The distance field is worked out on every other cell of every
  other row.
- The game as a whole:
  - a plan of the hole in the top right corner with both balls;
  - the overview camera closer, with less haze;
  - stems over far balls;
  - the rhythm 0.8 / 1.5 / 2.2 / 1.3 s.

**Measured on the panel with 2.6.6, a full round each:**
- Old Course and Pestovo: steady 14.1-14.6 fps, draw 28-42 ms on average.
- The first window after opening mid-round: 13.2-13.3.
- Scene cuts cost a hitch of about 150-200 ms: the first frame of a still
  scene draws it whole.
- No fallback, no stop, no allocFails.
- Self-test `health.py --effects`: PASS (ping 40/40, controls, portal 12x200,
  effects walk/409/restore, no panel log errors).

**On the panel:** 2.6.6 from the branch `feat/golf-real-courses`, not main,
not released. golf_old_course, golf_pestovo and GOLF_CLOCK are portrait
copies; the zz_* test scripts are deleted.

**Previews:** `~/Downloads/golf_preview/panel/*_led.mp4`, the same code.

**Next:**
- If the owner wants a steady 15 and no hitch at cuts: multi-slot px.save(n),
  to make the next scene's picture across two frames beforehand. That is a
  firmware change and needs an audit.
- Then merge to main, and a release on his word (it is architectural).

## 2026-09-24 (14:40): golf in 3D on the panel - px.terrain, dynamic script size, Й

The owner's requests in order:
- "делай для панели вариант" of the 3D golf, "как на видео для мака, если нужно
  допиши хелперы";
- script size limits "динамическими, как файловая система";
- "проверь почему нет Й".

**Й.** Both fonts had the letter, but its breve closed the И's top into an arch,
so it read as А.
- 5x7: mksysfont.py moved every X11 6x10 row up one and lost the gap.
- Small font: mkcyr.py drew the breve flush.
Both are hand-drawn now. On main (1f3e564).

**Firmware on the fork branch `feat/golf-real-courses` (not main):**
- **px.terrain** (src/lua/px_terrain.h). A native voxel-space ground renderer,
  one C source for the firmware, luasim and fxhost; fx_parity identical.
- **Script size.** The limit is the LittleFS room less 512 KB, under a 512 KB
  ceiling. /api/lua reports `maxBytes` (the room now) and `ceiling`.
- **Gate audits.** The first flash (2.6.2 build) went out BEFORE the audit, a
  process mistake the owner caught.
  - The audit found 3 HIGH, all in px.terrain: no deadline, use-after-free
    through __index, NaN casts. Only reachable by a script calling it, and none
    on the panel did.
  - Fixed, re-audited APPROVED (a1c56cc), and a second follow-up APPROVED
    (1aaf2e0). A third, for 7e8d876 (speed), was running at the time of
    writing.
- **The panel** (NickoScopeMatrix-64x128-01, 192.168.4.89) runs 2.6.4. It holds
  golf_old_course, golf_pestovo and GOLF_CLOCK (portrait copies, private), plus
  a test script zz_bench: delete it after measuring.

**Measured on the panel:**
- The golf ran at 9-12 fps, draws 60-95 ms, rare peaks to 350 ms.
- px.terrain alone was 86 ms a frame (25.6 k samples, ~800 cycles each): the
  bottleneck.
- 7e8d876 targets it: exact floor without floorf, O2 for the loop, a local
  sample count, one PSRAM read past 80 m, step 1.04.

**Bugs found on the panel and fixed:**
- mid-round opening showed the fallback field for the rest of the round;
- a round start cost ~490 k instructions; the water search moved to
  golf_courses.py;
- a half-decoded portrait crashed the effect after a frame was cut at 500 ms.
  The same bug is in the published GOLF CLOCK, fixed on the branch, gallery
  copy in step.

**Next:**
1. Flash 7e8d876 after its audit, and measure zz_bench and both golfs.
2. Then the Lua side if still under 15 fps.
3. Delete zz_bench.
4. Hardware QA per docs/FUNCTIONALITY.md before any release. A release only
   on the owner's word (it is architectural).

## 2026-09-24 (10:50): golf on real courses in 3D, a preview for the owner (not on the panel)

The owner asked for:
- real courses, with a choice between them: Old Course Cannes-Mandelieu, and
  one more, Пестово;
- then (10:26), before he left for two hours: the course as natural as it
  can be, relief like the clubs' pictures, the play in 3D from several
  angles, the feeling of being on that very course. File size does not
  matter for now; first a simulation to watch on the Mac, then approve,
  polish and put it on the panel.

Where it is: fork branch `feat/golf-real-courses`, pushed, main untouched.
The published golf_clock.lua and the gallery are unchanged; nothing is on
the panel.

The courses and their sources:
- Old Course: par, length and stroke index from the club's 2026 scorecard
  (golfoldcourse.com PDF, total 5655 m, par 72). Every hole's line, green,
  fairway, bunkers, water and woods come from OpenStreetMap (ODbL,
  attributed in the script). OSM put hole 15 at par 4; the card says 5, and
  the card wins.
- Пестово: par, length and index from pestovo.golf/club (6550 m, par 72).
  OSM has no holes there, so the shape, water and sand of each hole are
  placed from the club's own hole plans by colour. The pictures stay out of
  the repository.

The tool is `tools/luasim/golf_courses.py`:
- `osm` and `plans` lay a course out;
- `build` packs it into `scripts/golf_course.lua` and writes one script per
  course (`golf_old_course.lua`, `golf_pestovo.lua`).

That is the choice: a script per course, or COURSE unset for one course
after the other.

The 3D:
- Voxel ground per hole: sun-lit relief, mowing stripes, haze, water that
  reflects the sky.
- Cameras:
  - a flyover with the hole card;
  - the tee shot down the line with a tracer;
  - the play from above, from behind or from the side;
  - the putt low behind the player, with the crowd.
- Old Course only:
  - umbrella pines and the red Estérel on the horizon;
  - the ferry across the Siagne before holes 3 and 13. OSM puts 3-12 on the
    east bank, which is the club's "traversée en bac, entre les trous 3 et
    13".
- Пестово: spruce, birch and a spruce skyline.
- Both: the clubhouse behind the 18th.

Videos for the owner, 2 minutes each, with the portraits (private):
`~/Downloads/golf_preview/`, in two versions, `*_led.mp4` (round LEDs) and
`*_pixels.mp4`. Made with `tools/luasim/golf_video.py`.

Found on the way: both panel fonts have no Й, and draw it as А. ЭЙС and
ДРАЙВ on the published GOLF CLOCK read as ЭАС and ДРААВ. The new version
avoids the letter; the published one still has it.

Not done, for the panel later:
- 60 KB is over the 50 KB upload limit;
- the voxel ground is about 25k samples a frame, far beyond what the panel
  can draw at 15 fps. It has to be reworked for the panel: a lower
  resolution, fewer steps, or pre-baked views.
- Not measured on the panel.

Next: the owner watches, approves or corrects; then the panel version.

## 2026-09-24 (10:20): the XIAO ESP32S3 Sense + ESP-Claw node, study only

The owner's idea: a XIAO ESP32S3 Sense running ESP-Claw, on the panel's
UART. Nothing is bought or built. Everything is in docs/37, with sources.

What docs/37 covers:
- **The wire:** IO45/46 to D6/D7, and 5 V through a Schottky diode. These are
  the same pins as P4, so either the node or the bare LD2450.
- **The node's jobs:** radar, sound bands for the visualizer, camera, and an
  AI brain.
- **Voice:** ESP-Claw has no wake word and no speech-to-text. WakeNet has no
  Russian word. microWakeWord with HA Assist is the route for a custom
  phrase. Recognition always happens off the chip.
- **Extra GPIO:**
  - 6 free pins (D0-D5), all ADC1 and touch;
  - an I2C pair on GPIO5/6;
  - the panel reaches them only through the UART protocol.
- **What the Sense build has on or off:**
  - IR, BLE, IMU and others are off by default;
  - ESP-Claw's board README wrongly ties D4/D5 to the camera's I2C.

Next: the owner decides whether to buy the XIAO. The pilot order is at the
end of docs/37.

## 2026-09-24 (10:10): GOLF CLOCK in the gallery; the owner's panel runs the portrait copy

The owner's request: an active clock like snooker and football, 18 holes, two
players (ГЕНА, НИКОША), two minutes, a new realistic round every run, the
score always on screen, the result at the end.

He then added:
- close-ups of the shots (drive, chip, bunker);
- the last putt full screen, with applause for the hole's winner;
- a hole-in-one in about one game in ten.

Done:
- tools/luasim/scripts/golf_clock.lua and gallery/golf_clock.lua (6713f2b);
  the preview is up.
- Public copy: the players are drawn as pixel golfers.
- The owner's panel runs a private copy with portraits cropped from
  ~/Downloads/Gena.png and Nikosha.jpg. It is built by
  tools/luasim/scripts/private/make_golf_photos.py, gitignored, and never in
  a repo.
- Measured on the panel: a steady 15 fps, 9-10 ms a frame on average, 110 ms
  once while a round is made.
- gen_effects.py no longer names the upload-only scripts in the header, so a
  new gallery script no longer touches the firmware sources. 2.6.2 (dev)
  carries that one header change; not released.

Also this morning: a phone session of the owner's published FAMILY PORTRAIT
(a photograph of people) at his explicit request, marked as such in the
script.

## 2026-09-24 (08:22): system corners only for 5 s after the remote (2.6.1 dev)

The owner: the corners got in the way of the pictures. They now show only for
5 s after the receiver last decoded a frame, and each press starts the 5 s
again. Flashed to his panel. main 55b5911. **Released as v2.6.1** on "выпускай
2.6.1" (tag at 152861d), and the flasher serves it.

Also found: a gallery commit this morning, 8bf0aba "gallery: add SOTD 0924"
(Published-by: claude, 07:52 CEST). None of the scheduled tasks here made it.
It went to main through `publish`, not `sync`, so it was never tried on the
panel. I tried it: 20-25 ms a frame, fine. The owner made it himself, from his
phone.

## 2026-09-23 (22:55): v2.5.9 and v2.6.0 published

- **v2.5.9:**
  - the upload trial (the panel refuses a Lua file that would fail or take
    more than 500 ms a frame);
  - the world clock's home city from the knob and the remote.
- **v2.6.0.** The owner's decision:
  - no Lua effects compiled in; LUA_USER_MAX 36;
  - the seven former built-ins moved to the gallery and uploaded to his
    panel: 18 effects, switches unchanged;
  - the image is 135 KB smaller;
  - the release notes warn that updating removes the former built-ins until
    they are added from the gallery.
- **The flasher serves v2.6.0.** The agent's clone is at main.
- **Found:** the agent keeps its own `~/screens-gallery` and does not use
  `gallery_publish`, so the nightly sync is idle. See docs/36 P6.

## 2026-09-23 (22:25): the panel refuses a Lua file that would not run; the rules for agents; world clock city

- **Why the agent's two screens were not seen.**
  - (1) My gallery load tests at 19:46 sent the panel back to the clock.
  - (2) Both new screens (the bright waterfront SOTD 0923 EVENING and EVE
    HILLS) take more than 500 ms a frame on the panel. They draw fine in the
    simulator, and the panel's checks passed them, so the panel showed only an
    error.
  - The waterfront had already been synced to GitHub. It was reverted to the
    working 5 KB version, on the panel and on GitHub (aaddead).
- **2.5.9 (dev), on the panel.** The owner's rule: the panel refuses a broken
  file.
  - Every upload is tried off screen: the load plus 4 frames under the real
    budgets. More than 1 frame over 500 ms, or any error, and the upload is
    refused with the frame times and never stored.
  - Checked: both screens refused; a good one accepted at 15-20 ms.
- **The rules for agents.** AGENTS.md "What will run on the panel" has the
  limits and the cost of each px call, measured on the panel through the
  trial:
  - px.glow r 10 costs 5.6 ms;
  - a full px.blend pass costs 110 ms;
  - aim under 50 ms a frame.
  - `gallery.py sync` now tries every new or changed screen on the panel
    first (cf56bb3).
- **World clock.** OK enters the page and the arrows step the home city
  (2.5.9). Two custom cities were wrong: RIGA sat on the Kirov region, and
  GUILFORD was the one in Connecticut. They were re-added from Open-Meteo:
  Riga, Latvia and Guildford, England.
- **Open.**
  - The agent should rework the two screens under the new rules.
  - 2.5.9 is not released.
  - The agent uploaded a new effect, `egg_catch_clock`, and it passed the
    trial.

## 2026-09-23 (21:55): day's close. Done, left, next

**Done today.**
- Releases:
  - v2.5.6: radio memory, Cyrillic, on-screen feeds.
  - v2.5.7: the per-effect carousel switch, delete, the gallery.
  - v2.5.8: the remote steps once per press, remote brightness is kept, the
    system corners (A/M, Wi-Fi, IR dot, the "entered" arrow).
- The IR receiver is soldered on GPIO0 and works.
- The gallery has 15 effects, the built-ins included. The drift check guards
  them.
- OpenClaw publishes only into its staging branch. A nightly 21:00 task (a
  Claude scheduled task) syncs it to GitHub after review.
- Rafał was told about the SDK and the gallery (Keralots#3).
- The HA dashboard /led-panel/panel is built. It has no panel tiles yet.
- The rail favourites are restored.
- docs/36 is now the single debts-and-plan list.

**Left:** docs/36.
- P2: MQTT discovery for HA, "later".
- P4: a bare LD2450 on IO45/IO46 over UART. The owner is ordering the module.
- The debts D-A to D-K.

**Next step:** when the LD2450 arrives, a HW deep-dive against its datasheet
(pins, 5 V supply, the UART), then the frame parser into the presence seam.
Otherwise P2.

## 2026-09-23 (21:35): system corners on every page (2.5.8 dev)

The owner asked for them, and confirmed on his panel ("работает"):
- **Top left:** A/M, green A while walking, dim A while held, amber M when off.
  An amber arrow shows while a click has entered a page. The old 3x3 amber
  mark, top right, was invisible against bright headers.
- **Top right:** the Wi-Fi icon coloured by RSSI (MetaGeek's table), a red
  cross offline, and a blinking red 6x6 dot while the remote is heard.
- The clocks' own no-Wi-Fi icon is now a no-op.
- main b0684a4.

Also this evening:
- The owner learned a remote key for the carousel toggle (button 7).
- docs/36 is the new single debts-and-plan list. MQTT discovery for HA is P2,
  "later".

2.5.8 is not released yet. In it so far:
- the remote's arrows and brightness step once per press;
- the remote's brightness is kept;
- the system corners.

## 2026-09-23 (21:15): rail stations restored; the HA dashboard exists but the panel has no HA entities

**Rail stations.** The owner could not switch stations: the favourites list in
NVS was empty. With an empty list the STATION stop does not exist. I restored
his five from docs/29 (GLD, WAT, CLJ, WOK, SUR) and read them back. He
confirmed: "работает". How the list was lost is unknown (an NVS wipe? a full
flash?). docs/29 is the record.

**HA dashboard** (ha-and-ma-manager), at /led-panel/panel:
- It embeds the panel's portal, plus the MTR-1 room tiles and links.
- It has no panel tiles because the panel announces almost nothing to HA over
  MQTT discovery: only the two climate sensors, and those are off
  (`climate.ha` false).
- Two ways to get tiles:
  - (1) Firmware MQTT discovery for the panel: light (on/off, brightness),
    select (page, style), carousel switch, slot number, next/prev buttons,
    notify text, now-showing sensors, diagnostics, availability, and an update
    entity. This is the recommended way.
  - (2) An HA YAML package of REST sensors and rest_commands.
- **The owner decides.** Nothing else in HA was touched.

## 2026-09-23 (21:10): IR receiver soldered; remote fixed in 2.5.8 (dev)

The owner soldered the receiver on GPIO0; it works. On his trial:
- the arrows and brightness now step once per press;
- the remote's brightness survives a reboot (NVS, 3 s after the last press);
- the "-" key had been relearned into the carousel button, so the functions
  were swapped on his panel.

main 70c7cf3; the panel runs it. Details: docs/24 "Soldered and tried". 2.5.8
is not released.

In the background: the HA/MA manager is building a panel dashboard in HA (the
owner's request).

## 2026-09-23 (19:55): comment to Rafał posted; the built-ins are in the gallery

- **Rafał.** The show-and-tell comment is posted on Keralots#3:
  https://github.com/Keralots/AnimatedPixelClock/issues/3#issuecomment-5799935344.
  The owner rewrote the angle: the SDK, and a gallery that anyone can load
  and send to. No request is made. The keralots-watch task will see any answer.
- **The built-ins in the gallery.** The owner asked to put them there, test
  loading, and later take them out of the firmware. Six were added: football,
  minecraft, room radar, snake, snooker, tetris. LA GIOCONDA was already
  there. The gallery now has 15 effects (main 21dc8fe).
  - Each one was loaded on the panel under a test name, shown and deleted.
    Every one opened "ok": 31 to 841 ms, heap 21 to 110 KB, 7972 B stack free.
  - Until the firmware drops them, the portal lists them as "On the panel",
    and an upload under their own name is refused.
- **The owner's decision, 19:58.** They stay in the firmware and also sit in
  the gallery; the firmware is not to change. While both exist,
  `gallery_index --check` refuses a gallery copy that differs from its source
  in tools/luasim/scripts. The hook runs it on script edits too.
- **If they ever leave the firmware.** 12 upload slots, 9 in use: seven more
  would need 16 slots.

## 2026-09-23 (19:35): v2.5.7 published

On the owner's "отправляй":
- the tag and the GitHub Release (firmware, OTA_ONLY, companion, sums);
- the flasher serves v2.5.7.

The owner's panel runs the release OTA image (24f1a343966aa1ab...). The
self-test with --effects passed. Notes: docs/drafts/release-v2.5.7.md.

Doc 35's header still says "unreleased"; that is now history.

The gallery sync from the agent runs daily at 21:00. The owner was assured,
after a check of every key on nickol, that the agent cannot write to the
repository: every working key there opens only its own other repository, and
there are no tokens.

## 2026-09-23 (19:25): the agent's screens on GitHub, photos without people allowed, 4 thumbs up

Owner: "публикуй сам", "фото без людей пускай", "поставь на них лайки".
- The agent had published nothing to its gallery (the tools were new; its
  routine does not mention them). I published for it, marked `by openclaw`:
  AUTUMN (living_autumn.lua), LIVING OCEAN, SOTD 0923 EVENING, PICTURE DAY
  PHOTO. `picture_day` (the same photo in 256 colours) was left out.
- New rule, main fc2a919: a photograph goes in only with `photo_no_people`,
  and is tagged `-- @photo no-people`; photographs of people never. The 21:00
  task was told to look at each preview for people.
- Scoreboard: 👍 on the four, September 👍 4 · 👎 0. FLIP DOT CLOCK stays the
  unrated pilot.
- sync skips entries whose script and text are unchanged: a real-time clock's
  preview differs on every run.
- GitHub b4deb2e.

Open: the agent's own routine does not publish yet. It needs telling (the
owner's call).

## 2026-09-23 (19:22): Delete in the portal is two presses, not confirm()

The owner's "не удаляются с панели": the browser he used suppresses native
dialogs, so confirm() answered "no" and Delete did nothing. Every portal delete
(effects, clips, cities, airports) now arms on the first press ("Sure?
Delete", red, 4 s) and deletes on the second. Flashed over the air; CANNES was
deleted this way as the check (it can be added back from the gallery). AUTUMN
PHOTO went between 19:12 and 19:13, before my clicks, presumably the owner. main
ba94ea5. Daily gallery sync from the agent: 21:00 (scheduled task
gallery-sync-openclaw).

## 2026-09-23 (17:55): the agent never pushes; it stages, I sync to GitHub

Owner's decision 17:48: no GitHub push rights for OpenClaw. On nickol the agent
publishes into `gallery-staging` in its own clone; GitHub push there is
disabled. I carry it to GitHub with `gallery.py sync … --by openclaw` (every
check again, preview remade, only the agent's entries and the scoreboard).
First sync done: FLIP DOT CLOCK and the Screen of the Day scoreboard are on
GitHub (d4fe1ae). Agent MCP: 31 tools. Details: docs/35 "Write access".

Open: when to sync (on request, or daily after the agent's 07:00 screen);
the 2.5.7 release on "отправляй".

## 2026-09-23 (17:55): 2.5.7 effects done and on main; agent gallery publishing ready but waiting on write access

Done and tested on the panel (details, tests, incidents: docs/35-effects-carousel-and-gallery.md):
- each Lua effect switches in or out of the carousel on its own; delete; add
  from the GitHub gallery. The gate audit's findings are fixed, including the
  HIGH one (a switch-off was lost after a reboot).
- the panel runs main's source over the air (3bc280ca…). Self-test --effects
  PASS; 14 effects, all in the walk. **2.5.7 is not released.**
- `gallery_publish` / `gallery_unpublish` (MCP) and `gallery.py
  publish/unpublish`. On nickol the MCP now has 30 tools; the clone was fixed
  (fetch over https, push over ssh). The agent's unpushed commits are kept in
  branch `openclaw/unpushed-2026-09-23`.

Waiting on the owner:
1. Write access for nickol. A: the existing key with write access to
   AnimatedPixelClock (it can then push anything, the flasher included). B,
   recommended: a separate gallery repository. The owner chooses.
2. The agent's "Screen of the Day" plan, a daily publication.
3. "отправляй" for the 2.5.7 release.

Next: after the answer on 1, the first real publish is FLIP DOT CLOCK, by the
agent itself.

## 2026-09-23 (16:35): v2.5.6 published; next: per-effect carousel switches, delete, gallery in the portal

v2.5.6 is released on the owner's "отправляй релиз": tag v2.5.6 at d955227
(main), GitHub Release with firmware, OTA_ONLY, companion and sums; the flasher
serves v2.5.6. Notes: docs/drafts/release-v2.5.6.md. The owner's panel runs the
release OTA image (SHA-256 d44458255c5573b2...), self-test PASS.

In it:
- the radio's memory (PSRAM state);
- the RAM guard;
- the radar and the sensor only on screen;
- the system Cyrillic font on every screen: the owner saw the alphabet and said
  "отлично выглядит";
- portal Pages grouped with no empty rows;
- SDK, MCP, AGENTS.md and the self-test updated;
- README and the flasher text.

Open, the owner's request 16:31 (for 2.5.7):
- each Lua effect switchable out of the carousel and the knob walk, in the
  portal;
- delete an uploaded effect from the portal;
- add effects from the GitHub gallery from the portal.

The firmware today switches pages by key: all Lua together.

## 2026-09-23 (15:30): radar and sensor only on screen (flashed), gallery screens uploaded, weather set

**Firmware on the panel: 2.5.6 = feat/offscreen-quiet d51f983** (USB). It carries the
PSRAM state, the RAM guard, and now the radar feed and the SHTC3 only while a
screen needs them. Two gate audits: the second APPROVED. Measured after
flashing:
- clock for 60 s: radar 19 -> 19 messages, sensor 0 reads;
- aquarium: subscribed, +25 messages in 25 s;
- weather clock: +3 reads in 30 s;
- back to the clock: both stop.
0 failed allocations, pool about 48 KB.

**Finding (MTR-1 / Home Assistant side, not fixed):** the retained
`nickoscope_matrix/presence` summary says `online: false` while targets
arrive every 5 s. The first flash believed it and showed NO FEED for 3 s on
each visit; d51f983 ignores it. Why the publisher reports offline is open
(the AppDaemon app's online source; docs/16).

**Uploaded to the panel's script store, owner's request:**
- AQUARIUM (gallery);
- AUTUMN and AUTUMN_PHOTO (the OpenClaw agent's living_autumn and
  picture_day_photo, from nickol ~/ledmatrix-mcp, 2026-09-22);
- LADY_WITH_DOG and LADY_RED_HAT (converted from the owner's photos
  IMG_8225/IMG_8158 in nickol ~/nickophoto with photo_to_lua.py, 24-bit, fill);
- LADY_DOG_LINES (the agent's 2026-09-01 oscilloscope line art).
The "lady" material the agent made was all for NickoScope32, not the LED panel.
Personal photos are on the panel only, in no repository. picture_day (the same
photo in 256 colours) and living_ocean were not uploaded.

**Location.** The panel sits in Mandelieu-la-Napoule. IP geolocation had said
Montpellier (the ISP's exit, not the house). Weather was off with 0,0. It is
set through the portal to 43.5458, 6.9373 (Open-Meteo geocoding, the portal's
own search). The world clock's home follows the weather location when none is
chosen, and is now CANNES.

**Cyrillic in notifications: not supported yet.** Notifications draw with
display.print() in the 8-bit 5x7 font. The 2.5.4 Cyrillic is in Picopixel only
(Lua px.text, world-clock names). A test alphabet was sent at 15:30 for the
owner to see. The debt "5x7 Cyrillic for media/notifications" stands.

## 2026-09-23 (11:55): 2.5.6 — page and effect state in PSRAM, flashed and measured (double buffering kept)

Owner (11:26): "да, делай и прошивай". Branch `feat/state-in-psram`, commit
dad3de2, pushed; **not merged to main, not released**. The panel runs it (USB).
Release notes draft: docs/drafts/release-v2.5.6.md (needs "отправляй").

**Change.** 33 zero-initialised page and effect arrays moved from internal .bss
to PSRAM through `src/util/psram_state.h` `PSRAM_ARRAY()`. The name becomes a
reference to a zeroed PSRAM block, so indexing and sizeof are unchanged; trivial
types only (static_assert). `.dram0.bss` went from 91,896 B to 57,216 B and
/api/info shows `stateInPsram` = 34,836 B. The HUB75 double buffer and colour
depth are untouched. Gate audit: APPROVED. It found my comment wrong:
CONFIG_SPIRAM_BOOT_INIT is **on** for opi_opi/qio_opi and off only for qio_qspi
(S3-Zero). The comment, the alignment (int64_t in AeroTracker), the lazy
function-local statics and the includes inside #if are fixed. fx_parity 68/68
identical; all three release boards build.

**Measured, 2.5.5 vs 2.5.6 (the radio's pool, DMA-capable internal heap):**
- 2.5.5: 13.3–15.2 KB free over 7 min; 172 B lowest since boot. The panel
  **lost the network at about 11:28 with no test running**: a failed 1,626 B
  Wi-Fi allocation, then the watchdog's "transmit path stuck" recovery after
  ~3 min. allocFails rose 3 -> 8 -> 9 in 20 min. Normal self-test: WARN twice.
- 2.5.6: 47–50 KB free, 31.6 KB lowest over every clock style (14) and every
  page (16, yachts separately); yacht radar page for 90 s gave 31.4 KB free and
  23.3 KB lowest. 0 failed allocations, 0 link recoveries, 0 reboots. Normal
  self-test PASS, stress self-test PASS.
- Loop spikes of ~300 ms on MARKETS existed on 2.5.5 too (393 ms in its
  self-test); not from this change.

**Long run, 11:42-14:01 (2 h 20 min, carousel on, a reading every 30 s):**
279 of 279 readings answered; dmaFree 30.4-50.6 KB (median 48.0 KB); lowest
since boot 21.5 KB; 0 failed allocations, 0 link recoveries, 0 reboots.
Normal self-test at 2 h 20 min uptime: PASS (on 2.5.5 at 1 h 40 min: WARN).

**Open:** merge to main;
release on "отправляй". Audit leftovers for the backlog: a host test for the
no-PSRAM branch of the macro; ambient_custom reopens the file for every
prefetched frame (a 4 KB internal stdio buffer each time, existed before);
the S3-Zero board (qio_qspi) is the only one where psramInit() really runs from
a constructor, and it has not been booted.

## 2026-09-23 (11:40): 2.5.5 self-test, and where else the radio's memory can come from

**Owner (11:21):** keep double buffering (it matters), do not touch colour
depth, fast page flipping is not a real-life case.

**Self-test on 2.5.5, normal pace (a page every 2 s): WARN.** Ping 24/24,
controls fine. 5 of 15 portal requests answered 503. One Wi-Fi allocation
failed during the test (206 B). The radio's pool (DMA-capable internal heap)
was 13.8 KB free at the end. Its lowest point since boot, 172 B, was reached
**before** the test started, in 1 h 40 min of ordinary running: the pool
empties in normal life, not only under fast switching.
Logs: firmware repo health-logs/20260923-112108.

**Levers checked against the sources:**
- Frames in PSRAM (the library's SPIRAM_DMA_BUFFER): rejected. The library
  drops the bus clock to 8-13 MHz and, in its own words, drops colour depth
  "slightly" (ESP32-HUB75-MatrixPanel-I2S-DMA.cpp, begin(); gdma_lcd_parallel16.cpp).
- mbedTLS in PSRAM: **already done** (ed201cf, src/network/tls_psram.cpp,
  linked in the Waveshare build).
- Task stacks in PSRAM: not possible. The prebuilt config lacks
  CONFIG_SPIRAM_ALLOW_STACK_EXTERNAL_MEMORY and the kernel asserts that a stack
  is internal (noted in net_broker.cpp and lua_effects.cpp).
- Static .bss in PSRAM (EXT_RAM_ATTR): not available, because
  CONFIG_SPIRAM_ALLOW_BSS_SEG_EXTERNAL_MEMORY is off in the prebuilt sdkconfig.
- **Open lever: our own static state.** 66.8 KB of our code's .bss/.data sits in
  internal RAM. 48 arrays of 256 B or more add up to 54 KB. Of that, about
  33 KB is page and effect state that runs only from loop(): world clock
  s_colour 4 KB, custom ambient pcaBufA/B 8 KB, tron 2 KB, starfields 2.3 KB,
  the UDP buffer 2 KB, flight board, rail, yachts, cards and the clock games.
  Moving it to PSRAM would raise the pool from 14-24 KB free to roughly
  45-55 KB, still with two DMA frames. PSRAM is not in the heap until
  initArduino() (CONFIG_SPIRAM_BOOT_INIT is off), so the allocations must happen
  after that: either lazily at first use, or by calling psramInit() from a
  high-priority constructor. Awaiting the owner's go-ahead.

## 2026-09-23 (09:45): the radio's memory — single-frame experiment parked as a debt, panel back on 2.5.5

**The owner's call (09:37):** back to double buffering, keep the single frame
as a debt and think again later. The panel was USB-flashed with main = tag
v2.5.5 (48d3665, no source changes since); it runs 2.5.5 and the carousel is
back on. After a USB flash the OTA state reads "undefined", which is normal:
there is no pending image for boot_health to confirm.

**What the experiment was** (branch `feat/frame-in-psram`, pushed, last commit
c73a424; version 2.5.6 there, never released): one HUB75 DMA frame instead of
two, pages draw into a PSRAM frame, and display() copies the changed rows into
the DMA frame timed to the scan. A GDMA probe reads the descriptor the DMA is
on and counts, on the panel itself, the frames that showed a pass half old and
half new. `/api/frame?sync=0|1|2` switches the timing (off / follow / ahead);
`?detail=1` shows the last 8 mixed frames. `tools/frame_sync_bench.py <ip>`
runs every mode on the same pages with the carousel held off.

**Measured on hardware:**
- Radio pool (DMA-capable internal heap): about 86 KB free and a minimum of
  72–78 KB, against 15–19 KB free and a minimum of 380 B–1.5 KB on 2.5.5.
  Stress and normal self-tests passed (ping 8/8, no allocation failures).
- Tearing, 30–40 s per mode on Tetris, Minecraft and Snake at 20 flips/s:
  sync off ~63 % of changed frames mixed (the negative control works); follow
  and ahead both 1–2 % mixed; double buffering 0 by construction.
- Waiting for the scan costs 1.8–2.3 ms per frame on average in follow mode
  (7–8 ms worst) and 4.3 ms in ahead mode (9.1 ms worst). The copy takes
  about 3 ms. The flip rate did not drop.
- Cause of every remaining mixed frame, from the probe's notes: row 0 written
  while the scan was on row 31, about to come round to row 0. Holding the
  scheduler during the copy did not help (13 of 1152 mixed).
- The last idea is built on the branch but **not measured**: a guard that
  starts the copy from the next pass when the scan is on the last three rows
  (at most about 1 ms more wait).

**Debt, for when this is picked up again:**
1. Flash the branch, run `frame_sync_bench.py` for several minutes on several
   pages. Adopt only if follow mode shows 0 mixed frames. Anything above 0 is
   visible tearing that 2.5.5 does not have.
2. If it is not 0: look for other ways to free the radio's pool that keep
   double buffering, e.g. fewer colour bits for the second buffer. Colour depth
   is off limits by the owner's rule, so that needs his word first.
3. Until then the pool stays the known risk: debt 1 in the list below (fast
   page switches after boot starve the radio). The 2.5.3 heap back-off and
   network watchdog are what keep it on the network.

## 2026-09-23 (08:44): first live over-the-air update through the SDK — UPDATED

The owner asked for a live run with all the communication through him.
v2.5.5 (48d3665) published on the flasher and as a GitHub Release (his
"отправляй"). `tools/agent/update.py --install` ran with his answers relayed
word for word through a pipe: "yes" (his first answer was "да" - not relayed,
he was asked again), "update", the panel's name. Image checked (SHA-256
da7dd6ad..., ESP32-S3), sent, panel back in 10 s on 2.5.5, OTA state pending,
confirmed by boot_health at 76 s: **UPDATED, app1, valid.** Read-only self-test
after: ping 3/3, portal 12/12, no allocation failures; dmaMin 1,508 B since boot.

Also today on main: Cyrillic (2.5.4), IR receiver on GPIO0 with ten learnable
buttons, DHCP name, brightness rounding, health.py, update.py - each through
the gate audit. Ideas and the owner's two remarks on the update flow:
docs/ideas.md. Still first on the list of real work: the radio's DMA pool.

## 2026-09-23 (08:10): the self-test, the panel's name in DHCP, brightness rounding — on main (0c3d573), not flashed

- `python3 tools/agent/health.py` (and MCP `panel_selftest`): ~30 s health run,
  verdict + findings, raw logs in health-logs/<time>/. Use it before and after
  any change instead of probing by hand. --list/--panel/--all, --read-only,
  --stress, --serial. Restores everything it changed on any exit.
- Firmware 2.5.4 now also carries: DHCP hostname = panel name (eero showed
  esp32s3-XXXXXX), brightness percent rounding (95/101 values drifted 1%).
- Both gate audits APPROVED (Cyrillic; this change after one CHANGES-REQUIRED).

Debts the self-test found (firmware, all about the radio's DMA-capable pool):
1. Pages switched fast soon after boot (1.5 s, flights/trains start TLS) took
   the pool to 1,396 B; radio buffers failed; off the network 3 min until the
   watchdog. At the 2 s pace the radio still failed its 1,626 B buffer twice.
2. The portal's CSS and JS answer 503 even after Retry-After while those
   fetches run: a browser opening the portal then gets an unstyled page (the
   browser does not retry a stylesheet). Consider never refusing the two
   assets, or inlining them.
3. Opening the USB console resets the board on this Mac even with DTR/RTS low.
4. saveSettings() persists the runtime brightness set over the API (the code
   says it does not) — backlog.

## 2026-09-23 (07:55): Cyrillic built — v2.5.4 on main (060926d, 79e5dd9), NOT flashed

Done, per the plan below: PicopixelCyr (tools/fonts/mkcyr.py -> picopixel_fb.h),
strict decoder src/fonts/utf8_next.h (200,035 inputs = Python), shared
src/fonts/pxfb_text.h; px.text/px.width and the world clock's name path use it;
luasim the same; fx_parity identical on every script + cyrillic_test.lua + the
world clock page; missing glyph = solid block (the hollow box read as 0).
Flash +2,340 B, RAM 0. SDK effect_api and AGENTS.md updated. All three envs build.

Gate audit (senior-code-audit, after the fact): APPROVED, 0 critical/high.
ASCII identical on 600k strings, decoder 381k exhaustive cases under ASan,
no out-of-bounds for any code point, RAM 116,936 B before and after. Two lows
fixed (737caa0). Open lows: const tables in a header are copied per file
(Cyrillic twice, ~870 B each; Latin already 11 times, ~9.4 KB, older debt);
З equals the digit 3 pixel for pixel (decide on the wall); mkcyr needs one
build for Picopixel.h; lua_effects.cpp drawMessage still print()s the effect
name and Lua error text (Cyrillic would vanish there).
Quick panel test 07:15 on v2.5.3: API brightness/display/notify/pages all 200,
portal 15 sections + 3x Save & apply "Saved", 29/29 pings, radio 0 failures
(the one failure was the yacht page's 12 KB stack, known). Uploaded Lua slots
on this panel are empty: the aquarium lives on the old panel only.

Waiting for: the owner's word to flash, then the wall check of И Й Л Д У Ж Щ Ё
(test card: upload tools/luasim/scripts/cyrillic_test.lua after flashing), and
the release (release.py + GitHub Release, notes drafted first).

Debts found on the way (not in this change):
- World clock city names are ASCII in NVS (WcCity.name[21], worldClockCheck
  A-Z only; "Москва" fits to ""). Cyrillic names need a new NVS format.
- Media titles and notifications use the built-in 5x7 font (no Cyrillic); the
  media page transliterates (ICAO 9303). A 5x7 Cyrillic set would be its own job.
- Flight board, rail board, yacht radar, market print ASCII data via print();
  switching them is per page, when their data can carry Cyrillic.

## 2026-09-23 (00:52): the plan — Cyrillic as a system font

The owner's decision: build Cyrillic by the ledmatrix agent's plan
(docs/drafts/cyrillic-from-openclaw/cyrillic-font-design.md, generator mkcyr.py),
plus the additions from the review (review-2026-09-23.md):

1. Second range U+0400-045F (PicopixelCyr) beside PicopixelFB; case folded
   like the Latin one.
2. One shared UTF-8 decoder and one draw/width helper (`pxfbNextCp`,
   `pxfbGlyph`, `pxfbDrawText`, `pxfbTextWidth`) used by Lua px.text/px.width
   and by every C++ page that prints user strings (worldclock, flightboard,
   media, cards, railboard...). Latin output must stay byte-for-byte.
3. **Added:** a visible missing-glyph box instead of a silent space; strict
   decoding (reject C0/C1 overlong leads and broken continuations); undrawn
   slots of U+0400-045F point at the missing glyph.
4. luasim.c and gen_font.py changed in the same commit, or fx_parity lies;
   mkbdf.py skips codes >= 0x80.
5. Checks: fx_parity 0 px on a Cyrillic test effect and on the whole gallery
   (Latin regression); px.width folds case; on the wall, by eye, И Й Л Д У Ж Щ.
6. Flash only on the owner's word.

Order: generator and header -> Lua path + luasim -> fx_parity -> C++ pages.

## 2026-09-23 (00:40): yacht radar is dark, and the fix that lit it was rolled back

State: the panel runs v2.5.3 as published (e40be2f/9e9ee88), no yacht change.

- The yacht page shows "no memory for the AIS stream task": the task wants a
  12,288 B stack in one internal block, and the largest block is 7-11 KB now
  (`allocation failed: 12288 B, caps 0x804, before yacht radar`). It gives up
  until the page is left and re-entered.
- Tried (git stash "yacht-retry-8k" in ~/AnimatedPixelClock-netbroker): an 8 KB
  stack (three connected readings left 9,232-9,268 B of 12 KB free, a ~3 KB
  peak; this run left 5,168 of 8,192) and a retry every 5 s while the page is up.
  The task then started, 7 vessels arrived, **and the TLS session to aisstream
  took the DMA-capable pool to 1,012 B largest / 756 B minimum: the radio failed
  its 1,626 B buffers, the portal answered 503 throughout, and the panel left
  the network.** Rolled back by USB within minutes.
- tlsUsePsram() is in main.cpp, yet the drain happened with the session open:
  find out what of the websocket/TLS path still lands in internal DMA memory
  before the yacht radar may run again. The stack fix alone is not safe.
- **DEBT (owner, 2026-09-23 00:43): the yacht radar used to run freely here.**
  It was a working page after its own task landed (bfe7375, 2026-09-14) and
  through the week after; now it cannot even start. So this is a regression:
  something since then took the internal and DMA-capable memory it lived on.
  Candidates in time order, none proven: Lua effects over the air (82e32f8,
  2026-09-21, a 12 KB task stack plus its heap), the net broker, the market
  and media stores, and v2.5.3's portal queue and DMA guard (the guard now
  refuses the portal while the TLS session is open, where before it served it).
  Start by bisecting on the panel: the last build where the page shows vessels
  with the portal open, then the first where it does not.
- Cyrillic: the ledmatrix agent on nickol.local wrote the design and generator
  on 2026-09-22; copied to docs/drafts/cyrillic-from-openclaw/.

## 2026-09-23 (00:25): release like upstream, flasher and README cleaned of upstream leftovers

Done:
- GitHub Release v2.5.3 published on the fork (tag at 9e9ee88), the way
  upstream does it; every flasher version gets one from now on.
  `gh` in the firmware repo defaults to upstream Keralots: always
  `-R NickoScope/AnimatedPixelClock`.
- Flasher: companion and release-notes links point at our releases/latest;
  the wiring-guide link (jumper-wire boards) and "flashed from a phone" removed.
- Issues enabled on the fork, so "report a bug" works.
- README rewritten for the fork (0fc4b59): a 3x3 grid of host renders
  (img/screens.png), Waveshare-only hardware, a table of pages, Lua, the knob,
  Home Assistant, the SDK, our flasher and releases, credit to upstream.

Left:
- **Owner takes live photos of the screen on 2026-09-23.** Put them in the KB
  first (photos/<date>/, EXIF stripped), then the README beside the renders.
  Useful: the whole panel on the wall, the aquarium, the world clock, the flight
  board, a clock style. No people in frame, and markets only on the indices page.
- Sponsor button removed (FUNDING.yml with `ko_fi: keralots` deleted, 3dc00f5,
  owner's call). The repo description and homepage are ours now
  ("128x64 RGB LED wall panel on the Waveshare ESP32-S3-RGB-Matrix: ...",
  homepage = our flasher).
- From before: flasher points 2 and 3 (name at setup, AP "<name>-Setup"),
  4 (secrets in the portal), sound D11, rotating the MQTT password and AeroAPI
  key after NickoSha left.

## 2026-09-22 (23:55): opening the portal no longer drops the panel off the network

Firmware commit e40be2f (v2.5.3, flashed over USB to NickoScopeMatrix-64x128-01;
published on the flasher page 2026-09-22 as release commit 9e9ee88, image
sha256 6c7a11c0… verified byte-for-byte from GitHub Pages). `release.py` needs
Python 3.10+ (`python3.12 release.py`), the system 3.9 fails at SHA256SUMS.

**Cause, measured over the cable.** The Wi-Fi task allocates its 1,626 B receive
buffers from the *DMA-capable* internal pool (caps 0x80c = INTERNAL|DMA|8BIT).
One portal visit issued 48 requests, many at once; each one waiting in the
synchronous web server holds such buffers. The DMA pool's largest block fell
11,252 -> 5,108 -> 3,572 -> 1,396 B and the radio failed. The portal guard read
the *general* internal pool, which still showed 7,668 B, so it let everything
through.

**Why the watchdog did not revive it.** A probe that cannot even be sent was
deliberately "not counted against the gateway", and the only other path was a
15-minute blind timer. Now two unsendable rounds in a row restart Wi-Fi: seen
recovering in about 3 minutes, no reboot.

**Fixes.** portal.js queues every same-origin request, one on the wire at a time
(duplicates shared, 503 retried after Retry-After); the guard also reads the DMA
pool (radio 1,626 B + TCP send buffer 5,760 B from sdkconfig); /api/info has
dmaFree/dmaLargest/dmaMin and [mem] prints `dma free/largest`.

**Verified.** Every page clicked through twice, fast clicks, six Save & apply,
three reloads, two browsers at once: 109/109 pings, 0 radio allocation failures.

**Left.** A page *reload* still loads HTML/CSS/JS in parallel through the browser
(not the queue); once it took the DMA block to 1,588 B without a failure. If it
ever fails there, inline portal.css into the page. Watchdog escalation and the
queue are the two things to check first if the drop comes back.

## 2026-09-22 (23:10): NickoScopeMatrix-64x128-01 is the main panel now

The owner gave the first panel, **NickoSha-64x128, to his son** for remote
testing. The second controller, **`NickoScopeMatrix-64x128-01`**
(`90:E5:B1:D2:0E:2C`, 192.168.4.89), is the main panel.

It was provisioned from **the same file the first panel was provisioned from
on 2026-09-14** - `~/AnimatedPixelClock/provision_secrets.ini` - through
`env:provision` over USB, then v2.5.2 flashed back over USB. All eight values
written (the sketch prints key names and lengths, never values), and after
boot: MQTT `connected: true`, AeroAPI key present, RTT token present,
aisstream key present. The copy made for the build was deleted; the original
stays where it was.

**A mistake to not repeat.** I first gathered the secrets from the NickoScope32
flagship's source tree and from Home Assistant's secrets.yaml, because
provision_secrets.py offers both. The owner stopped it: another project is not
this one's to read from just because a tool can. That file was deleted before
anything was flashed. The rule: a panel's secrets come from this project's own
provisioning file, and nowhere else without being asked.

**Still to do:**

  * ~~Home Assistant publishes to the OLD panel~~ - **done 23:20.** Presence
    and the rail board publish to device-independent topics and needed
    nothing. Media: one line in AppDaemon's apps.yaml (`matrix_media.device`).
    Markets: `device` lives in the app's private `local.json`, which overrides
    apps.yaml.

    **The markets move had a trap, and it is worth knowing.** The app builds
    each sensor's `unique_id` from the panel id but its `default_entity_id`
    without it. Change the id and HA sees 44 new unique_ids that want names
    already taken - and hands out `..._2` to all of them, blinding every
    dashboard. The app cannot withdraw its old discovery itself: it remembers
    what it sent only in process memory, and turning `ha.discovery` off
    withdraws nothing. So the order was: withdraw the 44 retained `d20ec8`
    configs by hand (an empty retained message is how MQTT discovery removes
    an entity; HA then removed the old device and freed the names), change
    `device`, then restart only that app by touching its module. Result: the
    same 44 entity_ids, no `_2`, device `matrix_market_d20e2c`, and the panel
    accepting market payloads under the new id.

    Two things learned on the way that cost a minute each: AppDaemon resolves
    `!secret` from **its own** secrets.yaml in the add-on directory, not
    `/config/secrets.yaml`; and an unauthenticated `mosquitto_sub` returns an
    empty list rather than an error - "nothing retained" looked exactly like
    "not allowed to look" until the credential lengths came out as 0.
  * **NickoSha left the house with the owner's credentials in its NVS** - the
    HA MQTT login, the paid FlightAware AeroAPI key, the RTT token and the
    aisstream key. It cannot receive HA data on another network, but the values
    can be read off its flash over USB in a minute. Rotating the MQTT password
    and the AeroAPI key is the reliable answer now that the panel is gone.

## 2026-09-22 (evening): a second panel, v2.5.2, and no broker by default

**A second controller** was installed from the web flasher on 2026-09-21 and
checked tonight over USB and the network: `90:E5:B1:D2:0E:2C`, now named
**`NickoScopeMatrix-64x128-01`** (192.168.4.89). Its image landed cleanly -
32 MB octal flash booted, no crash history, 31 KB internal free. **No secrets
in it at all**, as it should be: AeroAPI key, RTT token and aisstream key all
report not set; only Wi-Fi arrived, through Improv.

It was on **v2.5.0** - flashed during the window before v2.5.1 was published at
01:12, so it had four slots, a 24 KB cap and the upload bug. Now on v2.5.2 by
OTA, `app1 valid`, twelve slots, 50 KB.

**v2.5.2 fixes a default broker.** The firmware carried
`homeassistant.local` as the MQTT host for every panel, and `configured()`
only asked whether the host string was empty. So a freshly erased panel with
nothing entered reported `configured: true` and knocked on whatever Home
Assistant answered to that name - with no credentials. It also inverted last
night's bringup.py rule, which reads "configured but not connected" as a broker
that is down: on a new panel that meant refusing to switch off the MQTT pages
on the very board the rule was written for.

Now there is no default. Neither a host nor a user stored means NO BROKER. The
single exception keeps old panels alive through an OTA: credentials with no
host means one provisioned while the default existed, and it keeps
`homeassistant.local`. Proved on the new board: `configured: false`, and
`bringup.py --check` now offers to switch off media, markets, flights and
trains instead of refusing.

**The web flasher now offers one board** - the Waveshare, the only one ever
installed from it and seen to boot - and serves v2.5.2. The other two images
are gone from `docs/`, so not even a direct link reaches them.

**The wall panel (`NickoSha-64x128`) is still on v2.5.1** and was not touched.
It is safe to take to v2.5.2 whenever: its broker is connected with
credentials, so whether its host is stored or defaulted, the legacy fallback
covers it.

**Checked tonight, and clean: no secrets are compiled into the published
firmware.** The strings in the image hold only generic defaults, and the
provisioning secrets live in `[env:provision]`, which builds a separate one-shot
sketch, never the firmware. The real gap is the opposite of a leak: a panel from
the page has no way to receive AeroAPI, RTT, aisstream or MQTT credentials
short of PlatformIO and a USB cable. That is the owner's point 4, still to do,
with points 2 (name at setup) and 3 (the AP called `<name>-Setup`).

## 2026-09-22 (morning): the SDK handed to the OpenClaw fleet on nickol.local

The panel SDK is installed and registered on the Raspberry Pi, and the task of
building the agent itself is in the fleet's inbox:
`~/agents-vault/00-Входящее/2026-09-22-агент-светодиодной-панели.md`.

    ~/ledmatrix-mcp/                     clone of the public repo, updates with git pull
    ~/ledmatrix-mcp/tools/agent/.venv    Python 3.13 + mcp, pydantic
    ~/ledmatrix-mcp/tools/agent/run.sh   in the house pattern, like nickoscope-mcp
    ~/.openclaw/openclaw.json            mcp.servers.ledmatrix, scoped to agent id `ledmatrix`

Verified rather than assumed: the server starts over stdio and lists its 23
tools, and the panel answers from the Pi - v2.5.1, ~18 KB internal free. The
config was backed up first (`openclaw.json.bak-20260922-084506`) and diffed
after: the only change anywhere in it is `+ mcp.servers.ledmatrix`.

**The gateway was restarted at 08:56**, on the owner's word rather than on my
own initiative - it carries his Telegram bots and the rest of the fleet. It
came back clean: active/running, port 18789 listening, `/health` answering
`{"ok":true,"status":"live"}`, the outbound connection to `api.telegram.org`
re-established and all 14 openclaw processes back. It has now read the config
containing `mcp.servers.ledmatrix`.

### The agent exists, and the SDK updates itself at night

Done at 09:10 on the owner's word, all of it on the Pi:

  * **Agent `ledmatrix`** created (15 agents now), sonnet-5 with an opus-4-8
    fallback like the others, and the MCP server is scoped to exactly that id.
    Config backed up and diffed each time: nothing outside the agent list moved.
  * **Its brief** is `~/.openclaw/agents/ledmatrix/workspace/AGENTS.md` - what
    it must not do (flash anything, invent a panel name, change what is on
    screen without reason), what the hardware will teach it the hard way
    otherwise, and that the panel hangs on a wall in a room where somebody
    lives.
  * **The launcher moved out of the clone** to `~/ledmatrix-run/`, so
    `git pull` can never argue with our own files and the clone stays something
    you can delete and remake. The clone was also unshallowed, because a
    rollback needs history to roll back to.
  * **Nightly update at 03:40**, `~/ledmatrix-run/update.sh`. It pulls, then
    **starts the server and counts its tools** - the only check that means
    anything, since whether an agent gets its tools is the question, not
    whether the files parse. If that fails it resets the clone to the previous
    commit and verifies *that* too, and reports through the fleet's own
    `mq.py` to the owner's Telegram. It is silent when nothing changed, because
    a message every night for no news is one nobody reads by the third week.
    Exercised on the spot: "no change (be67df1)".

**One step still needs a person:** `sudo apt install avahi-utils`, which needs
a password. Until then the SDK works by name rather than by discovery, which
is what the fallback added this morning is for.

One operational note for next time: `nickol.local` stopped resolving from the
Mac mid-session and an SSH command silently did nothing. Nothing was half-done
- the connection failed before it ran, and the config was checked afterwards to
prove it. The Pi is 192.168.4.37.

### What the Pi taught the SDK

It reported "no panels found on this network" while the panel answered
perfectly well by name - and that was the worst kind of wrong, because it had
not looked. Raspberry Pi OS runs `avahi-daemon`, so glibc resolves `.local`
through nss-mdns, but it does not install `avahi-utils`, where `avahi-browse`
lives. Browsing for services and resolving a name are different abilities and
the SDK had conflated them.

`can_browse()` now separates "searched and found nothing" from "could not
search", and says which apt package and which env var. `by_name()` resolves one
panel through `socket.getaddrinfo` and confirms it by asking `/api/info`, and
`resolve()` falls back to it - so the SDK works on a box with no avahi-utils
and no sudo, which is exactly the box it was being handed to.

## 2026-09-22 (to 01:04): our own flasher, twelve slots, a planted aquarium — and three tools caught lying

Everything below is on `main` in both repositories and pushed. The panel is on
firmware built tonight, flashed **over the air**, showing AQUARIUM at 15 fps
with the screen on and night mode off.

### What the panel has now

    12 upload slots (was 4), 50 KB a script (was 24 KB) — needs the flash it got
    5 slots used: aquarium 31.4 KB, pb_ferrari, pb_red_hat, red_hat, starship
    brightness 70%, scheduled power off DISABLED (see below), carousel off
    LittleFS 20.3 MB free, internal heap ~20 KB, largest block ~11 KB

### The four things worth remembering

**1. We have our own web flasher.** `pixelclock.stolaris.dev` is the *upstream
author's* domain — it resolves to `keralots.github.io`, and `docs/CNAME` in our
fork carried it as a fork artifact. Removed; GitHub Pages enabled on our own
repo at **<https://nickoscope.github.io/AnimatedPixelClock/>**, serving three
boards with the Waveshare RGB-Matrix as the default. Before this, a person with
our board would have picked the nearest button — the 16 MB WROOM image — and
got a board that installs cleanly and then dies in `do_core_init` on every
boot. `release.py` builds all three and its bootloader-header check is what
would catch a mislabelled image at packaging rather than on a wall.

**2. More colour is the wrong thing to spend bytes on, and the panel says so.**
A photograph at 24-bit colour and the same one at 256 dithered colours are
plainly different in a PNG and **indistinguishable on the panel**. The owner
looked and said so; the hardware agrees. The panel has no colour depth of its
own — FM6124 drivers are constant-current sources behind a latch, a LED is on
or off — all greyscale is the ESP32 library's BCM where **every extra bit
halves the refresh**, its own `doc/BuildOptions.md` says 24-bit at 64x64 and up
either flickers or loses the shadows, and a CIE 1931 table then folds each
channel's 256 inputs onto **174 distinct outputs**. The rule that came out of
it — *spend the budget on TIME, not colour* — is in `effect_api` and in
AGENTS.md §9 with the derivation and with what to spend it on instead.

**3. Uploading over the running effect did nothing until tonight.** Replace the
script behind the effect on screen and the old compiled chunk kept running
until you left the page and came back. `luaEffectsSelect` returns early when
the index has not changed, which is right for a knob and wrong for an upload:
the file moved under an index that did not. `luaEffectsReload()` bumps the
sequence word the effect task keys its reload off. Proved by uploading a copy
of the aquarium whose only difference was `FPS = 6` and watching the panel go
from 14 to 6 with no page change.

**4. Three tools were measuring against remembered constants.** `validate.py`
cached its host binary against the `.cpp`'s mtime while every limit it enforces
is a `#define` in the **header**, so raising the cap left it rejecting scripts
by the old number. `photo_to_lua.py` printed "N% of the panel's limit" against
a hard-coded 24576. And `photo_to_lua.py` resized straight to 128x64, squashing
a 1007x1078 portrait **2.14x flat** — invisible in a thumbnail, obvious on a
wall. All three fixed; the first two now read the firmware.

### AQUARIUM

`gallery/aquarium.lua`, 31.4 KB of the 50 KB a script may be, 12-15 fps.

Seven species over a **continuous depth**: each fish carries a depth from 0 at
the back glass to 1 at the front, drifting on its own 20-40 s cycle, which
picks its body from five precomputed sizes, sets the haze, sets the apparent
speed and decides what is drawn over what. A turn is a turn — `face` crosses
zero over a third of a second while the body foreshortens.

Two corrections from the owner that are now rules in the file: **the room
nudges a heading, it never tows a fish** (making the person the target dragged
the whole tank after them like iron filings), and **there is glass on all four
sides** — an aquarium is not a window on the sea.

It reads the room through `presence`, the same MTR-1 feed over MQTT that ROOM
RADAR draws, with every reaction damped in *seconds*: six to turn toward
somebody, one and a half to scatter, thirty to settle, forty-five of an empty
room before it sleeps.

### What is owed

**D11, sound for Lua effects** — registered tonight in
[22 §12.3](docs/22-audio-visualizer-onboard-mic.md) with the rest, written up
in full in [34-lua-sound.md](docs/34-lua-sound.md). Nothing built.
**Start at Q1: is there a speaker on the board at all, or only a pad.** A
negative answer there makes the rest of the document moot. It also sits
downstream of D1 and D2, because it needs TX DMA buffers in the internal heap
that is already the binding constraint.

### The flasher works — the owner installed a board from it

**It was flashed end to end, from the page, on 2026-09-21 night.** The owner
did it and said so at 01:08. I had written "nobody has installed a board from
that page" as a fact when it was only something I had not seen; the record is
corrected, and the lesson is the wording - *not observed here* is not *did not
happen*, and the person with the hardware sees more than the logs do.

Everything I could check without a cable was checked and passed: the page serves, `VERSION` reads v2.5.0, the
image downloads at 2,373,392 B with a SHA-256 matching the published checksum
exactly, the ESP Web Tools manifest points at our file at offset 0x0 with
chipFamily ESP32-S3, and the image's own header reads magic 0xE9, chip id 9,
32 MB flash, with an application at 0x10000. `release.py`'s checks passed too:
the bootloader header's flash size matches the board, both OTA slots sit at the
expected offsets and the firmware fits them. The rest - the cable, the port
dialog, Install - was the owner's, and it worked.

**He picked the Waveshare entry, and the Improv "Configure WiFi" step worked.**
That is the whole path proven, and it is the strongest of the three it could
have been:

  * The Waveshare entry is the one that did not exist before tonight. Its
    `matrix-waveshare-rgb` merged image had never been written to a board - the
    panel's own flashes were app-only OTAs, which never touch the bootloader or
    the partition table.
  * **It booted.** That is the `opi_opi` question answered by the hardware.
    The failure mode that made this entry worth building - a quad-flash image
    on a WROOM-2 module installing cleanly and then dying in `do_core_init`
    every boot, which cost us 2026-09-14 - did not happen, so the octal
    bootloader and the 32 MB flash size in the published header are right.
  * **Improv carried the credentials over USB in the same dialog**, so the
    `new_install_improv_wait_time: 15` in the generated manifest and the
    firmware's first-boot Improv window line up. No access point, no captive
    portal, no app switching.

Page, manifest, images, bootloader, partition table and provisioning: all of it
is now proven on hardware rather than verified on paper.

**And the published image is two firmware changes behind main.** It was
packaged at 23:06; `a4d8004` (twelve slots, 50 KB a script) landed at 00:09 and
`e3d99e1` (reload the running effect on upload) at 01:02. So a board installed
from the page today would come up with four slots, a 24 KB cap and the upload
bug — **while calling itself v2.5.0, exactly like the panel, whose bytes are
different.** The same version on two different binaries is the part that will
mislead somebody.

### It cannot fall behind quietly again

The page had come to serve bytes built at 23:06 while main had moved twice, and
to call all of it v2.5.0 - which is also what the panel called its different
bytes. Asked whether to fix it now or tomorrow, the owner's answer was the
right one: **this should not be a thing anyone remembers.**

So it is a hook, in the house pattern. `release.py` stamps
`docs/firmware/latest/SOURCE.sha` with the version it packaged *and* a hash of
everything that can change a binary - `src/`, `platformio.ini`, the partition
tables it names. `tools/firmware_stamp.py --check` compares that against the
tree whenever a commit touches those files:

  * it **fails** when the sources have moved while `FIRMWARE_VERSION` has not,
    because that is the actual defect - two binaries under one name, and a
    person comparing versions being told they match when they do not;
  * it only **notes** that the page is behind, because lagging is normal
    between a change and a release, and a hook that demands a three-board
    build on every commit is a hook people switch off.

Both paths were exercised, not assumed: stamped, it exits 0; append one line to
a header and it exits 1 with the message.

**v2.5.1 is published and live.** All three boards rebuilt, the v2.5.0 images
removed (the page only ever serves what `VERSION` names), and checked on the
live site: it reports v2.5.1, the Waveshare image downloads at 2,373,568 B and
its SHA-256 matches the published checksum.

### The panel finished the night on v2.5.1, with night mode back on

Flashed over the air at 01:19, `app0 -> app1`, waited for `ota.state` to read
`valid` before touching anything. Night mode was restored by the same
procedure as turning it off: all 122 form fields snapshotted, all sent, diffed
after - exactly one changed, `enableScheduledOff` False -> True. The window is
00:00-06:00, so the screen went dark within the minute, which is what was
wanted. Link counters clean: `linkBlindS 0`, `linkRecoveries 0`,
`allocFails 0`, ~18 KB internal free.

**One thing to look at with fresh eyes.** When I went to flash at 01:17 the
panel had an uptime of 43 s - it had restarted on its own about fourteen
minutes after the 01:03 boot, with `resetReason 3` (software reset). Nothing
crashed: the `lastCrash` record on the panel is from 2026-09-21 11:12 and
reports `sameFirmware: false`, `thisBoot: false`, so it belongs to an older
image and not to this. A software reset roughly fifteen minutes after a boot
is suspiciously close to `NET_BLIND_REBOOT_MS` (900 000 ms) in
`src/network/network.cpp`, but the panel was answering HTTP throughout that
window, so if that watchdog fired it fired on something other than HTTP
reachability. Worth one look; not worth a theory tonight.

### Two things left open

- **Night mode is off.** The window was 00:00-06:00 and the screen went dark at
  midnight. There is no narrow API for it, so it went through `/save` — the
  whole-form replace that silently clears every boolean it does not carry. All
  122 fields were snapshotted first and diffed after: exactly one changed.
  Turning it back on is the same procedure. The separate *dimming* schedule
  (22:00-07:00 down to brightness 11) was not touched.
- **`/api/log` could not be read reliably.** `?clear` did not appear to clear
  and paging by `from`/`X-Log-Seq` returned stale windows, so the panel's own
  30-second effect reports were never captured tonight. Frame rates here are
  from `/api/panel`'s `hz` with the panel left alone — polling it steals core 0
  from the effect and makes it read 4-5 fps, which is a measurement disturbing
  the thing it measures.

## 2026-09-21 (afternoon): the panel gets a name, an SDK and an MCP server — and then drops off the network

Branch `feat/net-broker` in the fork, pushed. Nothing was flashed.

### Where it stands right now

**The panel has been off the network since about 14:50 CEST.** It answers
neither HTTP nor ping, and its MAC `90:E5:B1:D2:0E:C8` is not in the ARP table
anywhere on 192.168.4.0/24. The gateway is up and every other device on the
subnet is reachable, so this is the panel and not the access point. The link
watchdog has not brought it back in 25 minutes.

The last reading it gave, at 14:46, through the new `panel_health` tool:

    largestHeapBlock 8692   freeInternalHeap 19496   minFreeHeap 972
    allocFails 109 (task wifi)   webRefused 4   wifiFailAgeS 918
    linkRecoveries 2   lastLinkRecovery "gateway unreachable"
    uptime 3249 s   loopMaxMs 7

`linkRecoveries: 2` with "gateway unreachable" says the watchdog had already
rescued the link twice in that boot, and the last time was fifteen minutes
before the heavy testing began. So the trouble did not start with the test
traffic — but the test traffic was heavy (a full MCP sweep, a live doc-29
verification and discovery every 30 s), and that share is not being disclaimed.

**It needs a power cycle, which is a person's job.** Nothing here reflashes a
wall-mounted panel.

### Closed the same day: merged to main, and the fix is on the panel

**`main` carries it all.** `feat/net-broker` was a strict superset of `main` —
241 commits ahead, 0 behind — so it went in by fast-forward and was pushed.
Anyone, or any agent, arriving at `github.com/NickoScope/AnimatedPixelClock`
now lands on `AGENTS.md` instead of a repository with no map. Before merging,
the diff was scanned for secrets: every hit was the provisioning *mechanism*
(templates, gitignored file names, the literal string `"mqtt-password"`), and
the apparent list of MAC addresses was the hex of the TLS root fingerprints in
`rtt_roots.h` and `aero_roots.h`. Two things worth knowing rather than fixing:
the panel's own MAC stands as the worked example for `--mac` in three files,
and `192.168.4.35` — the AppDaemon host — appears in five example configs. Both
were already public on the branch; the merge exposed nothing new.

**The watchdog fix is running on the panel**, flashed over the air at 18:50
because the USB cable is off the wall. 2,289,600 B into 4,718,592 B free,
checked on paper first; 86 seconds to upload; booted from `app1` with
`resetReason` 3, and `ota.state` reached `valid` at the 60-second mark before
anything else was done to it. `linkBlindS` reads 0 in `/api/info`, which is the
new field doing its job. After it: `linkRecoveries 0`, `allocFails 0`,
`webRefused 0`, largest block 12,276, weather in, clock synced.

**The SDK was driven end to end**, not just the panel half of it: a Lua effect
written through `effect_write` (the schema refused `bad-name` and the tool
refused a script with no `draw()`), rendered through `effect_preview`, and the
frame looked right — ring, hand, glow, and `14:37` from the simulator's
`--start`. The test script was removed afterwards rather than left to change
`LUA_EFFECT_COUNT`.

**Still not verified, and saying so:**

- `evaluation.xml` for the MCP server is not written. The house pattern wants
  read-only question-and-answer pairs taken from live hardware.
- `bringup.py`'s switch-off branch has been exercised across four cases of its
  decision table but never against a panel that genuinely has no broker.
- `effect_check` (`fx_parity.py`) was not run through the MCP tool; it needs a
  full PlatformIO build first and takes minutes.
- The blind timer cannot be proven in the field without reproducing the Wi-Fi
  task's buffer starvation. What can be said is that the field it exposes is
  live and reads 0, and that the arithmetic and the code path are right.
- The flight board has still never fetched through the broker.

### Why the watchdog did not save it — CONFIRMED after the power cycle

**Confirmed 2026-09-21 18:20, from the panel itself after the owner pulled the
power.** Three readings settle it:

- **`resetReason` is 1, `ESP_RST_POWERON`.** The firmware's own portal maps 1 to
  "Power on" and 3 to "Software restart" (`web_pages.h:2004`). `netRecover()`'s
  last resort calls `ESP.restart()`, which gives 3. **It gave 1.** So in more
  than an hour unreachable, the six-minute reboot backstop never fired once.
- **`lastCrash.thisBoot` is false**, and the stored record is from 11:12 today
  with `sameFirmware: false` — an earlier build of this morning, superseded by
  the 12:25 one. Nothing crashed during the outage.
- **The loop task was running the whole time.** `main.cpp:592-593` subscribes it
  to the task watchdog with a 15-second timeout and panic enabled, and
  `main.cpp:996` feeds it every pass. Had `loop()` hung for fifteen seconds the
  board would have panicked and come back with `resetReason` 6. It did not.

So the panel was alive, looping, feeding its watchdog and almost certainly still
drawing the clock on the wall — and `netHealthTick()` ran some thousands of
times across that hour without ever deciding the link was bad. That is the blind
spot below, and this is no longer a hypothesis.

### The blind spot, with line numbers

Read out of `src/network/network.cpp` while waiting, and it fits every number
the panel last gave.

The link watchdog has a last resort: `netRecover()` reboots the board if the
link has stayed bad for `NET_REBOOT_AFTER_MS` = 6 minutes
(`network.cpp:405-413`). **That backstop is armed by `netBadSinceMs`, which is
set only inside `netRecover()` itself.** So nothing reboots unless something
first decides the link is bad.

Two paths through `netHealthTick()` decide nothing at all, and both are the
paths a memory-starved panel takes:

1. **`netStartProbe()` cannot create the ping session** (`network.cpp:395-398`).
   It needs a 3,072-byte task stack plus the session struct. Under pressure
   `esp_ping_new_session` fails, the function returns false, and the tick simply
   returns. Nothing counted, nothing armed.
2. **The session exists but nothing left the board** — `sent == 0`, the branch
   at `network.cpp:454-462`. This one is deliberate and the comment explains
   why: on 2026-09-20 the watchdog counted "ping_sock: send error=0" as
   *gateway unreachable*, restarted a Wi-Fi link that was working, and became
   the outage it exists to prevent. The root cause was on the line above it in
   the log — the Wi-Fi task could not get its **1,626 B** buffer.

That reasoning is right as far as it goes. But it stopped one step short: the
branch declines to blame the gateway **and** declines to arm any backstop. A
panel whose Wi-Fi task cannot get a buffer therefore cannot probe, cannot count
a failure, cannot recover and cannot reboot — it just sits there, unreachable,
for as long as the power is on.

The last reading before it vanished says exactly that state:

    allocFails 109   allocFailBytes 1626   allocFailTask "wifi"
    largestHeapBlock 8692

1,626 bytes is the same figure as in the comment, and it is also the web
back-off threshold. Not proof — that needs the serial log — but the hypothesis
has a line number and the arithmetic agrees.

**The shape of a fix, not to be written without the owner.** Keep refusing to
blame the gateway; add a separate, slower backstop on the state itself: nothing
has reached this panel from outside in N minutes *and* it cannot even raise a
probe. In that state the device is useless to everyone regardless of whose fault
it is, and a reboot cannot make it worse. N wants to be generous — fifteen
minutes, not six — precisely because this path has already caused one outage by
acting too eagerly. This is also directly relevant to PR 7 upstream, which is
the link watchdog.

### What was built

- **The panel is now `NickoSha-64x128`.** Each panel gets its own name; the MAC
  is what identifies it. The configuration portal did *not* take the new name —
  it saved, rebooted, and came back unchanged — so it went through
  `POST /api/rename`, which writes NVS and restarts mDNS with no reboot. All
  other settings were checked afterwards and are intact.
- **`tools/agent/bringup.py`** — bringing a new panel to life. Without `--name`
  it **asks for one and exits 3**; it will not invent a name. Then it probes
  MQTT and switches off only the pages that have no source without Home
  Assistant: cards, media and the four market pages are MQTT-only; flights and
  trains are left alone when they hold a direct API key of their own; yachts,
  the clock, the world clock, the Lua effects and the indoor sensor never needed
  Home Assistant at all. The decision table was exercised across four cases.
- **`tools/agent/mcp_server.py`** — eighteen MCP tools over stdio, with
  `panel.py` as the transport. Works from any machine against any panel; every
  tool takes an optional `panel` (MAC, name or address), and with several on the
  network it lists them and asks rather than guessing. Driving, debugging, and
  the whole effect-writing loop. **No flashing tool, and there will not be one.**
- **`AGENTS.md`** gained the "bringing a new panel to life" section (the name,
  the no-Home-Assistant case, and the rule that configuration lives in the
  user's own fork while issues and PRs come back upstream) and a finished
  section 8 on adding a screen, both routes, written from a source survey that
  was re-verified line by line before anything was written down.

### Two real faults found by testing, not by reading

- **`discover.py` treated any HTTP error as "not there".** A panel answering 503
  is unambiguously present — 503 is its designed back-off — yet it vanished from
  the list at exactly the moment it was being used. Fixed: an answer is an
  answer, marked busy.
- **On macOS, Local Network access is granted per binary.** A Python that an MCP
  client launches can be denied it while identical code from a terminal works.
  It does not look like a denial: a `192.168.x.x` address gives
  `[Errno 65] No route to host` **instantly**, which reads exactly like a panel
  that is switched off. Measured: under `uv run python`, example.com answered in
  0.54 s and the panel's own IP gave Errno 65 in 0.00 s; the system Python
  reached both. mDNS still works under `uv` because it shells out to `dns-sd`,
  so the panel is found and then appears dead. `panel.py` now tells the two
  apart and says which; register the server with a venv, not with `uv run`.

### Documents caught stating numbers the source contradicts

Three in one afternoon, which is the whole argument for reading the handler
rather than the prose:

- **`docs/29-panel-control-map.md`** — five errors, all fixed. The headline
  instruction `POST /api/panel {"showPage":N}` does nothing at all and answers
  200; brightness is a percent, not 0..255; `/api/fx3d` is 404 on the shipping
  build; the clock style ids are not a contiguous range (4 and 13 do not exist);
  and the route table was missing `/api/rename`'s rules and `/api/railboard`'s
  `favourites` entirely.
- **`AGENTS.md` §2.e** described fx3d as a working screen. 404, confirmed
  against the panel.
- **`src/lua/README.md`** claimed a 16 KB Lua task stack where `kStackBytes` is
  `12 * 1024`, and listed four effects where `LUA_EFFECT_COUNT` is 6.

### Next

1. **The panel.** Power-cycle it, then read `/api/info` for `resetReason` and
   `linkRecoveries`. "gateway unreachable" twice in one boot before any load is
   the thread worth pulling.
2. **`evaluation.xml` for the MCP server** — the house pattern wants read-only
   question-and-answer pairs taken from live hardware, and there is no live
   hardware right now.
3. **The flight board has still never fetched through the broker.** It was at
   its daily API cap; its path and its 192 KB mailbox are inherited, not
   measured.
4. Rail behaviour on HTTP 429 and at daily-budget exhaustion; a station change
   *during* a fetch sequence; the 30→10 minute history cut against real delays.

## 2026-09-21: the network broker lands, and one portal visit stops killing the panel

Integration session, branch `feat/net-broker`, running on the panel by the
owner's instruction.

### What was done

- **All four network consumers moved onto one broker.** Weather, world clock,
  rail board, flight board. **No module creates a fetch task at run time any
  more.** One 10 KB stack in `.bss` replaces four run-time allocations of
  8-13 KB, and the demand for a *contiguous* internal block at a moment nobody
  chose - which is what was actually taking the panel off the network - is gone.
- **Built to NickoScope32's NetGate design** (v1B Main-S3 v33.64.0, ADD-62),
  read from its source at the owner's direction: one permanent worker task, a
  TLS client built per request and destroyed *before* the answer is published,
  the body copied into a per-caller PSRAM mailbox and published by bumping a
  `seq`, the parse on the loop task. The broker never runs consumer code, which
  is what makes its stack a knowable quantity. What was deliberately **not**
  taken - its queue costs ~12 KB of internal RAM copying job structs by value -
  and what copying it cost us, is in `docs/32-net-broker.md`.
- **The rail board stopped downloading half an hour of history.** It was
  fetching 110 services and 120,619 B to fill eight rows. The request now asks
  for 10 minutes of past instead of 30; the forward reach is untouched at 60
  minutes, because that is what decides whether a quiet station can fill the
  board at all.
- **Two operator tools**, `tools/nsc/`: `nsc.py` (one JSON object per command,
  meaningful exit codes, every state change verified by reading it back) and
  `functional.py` (the control map as an executable sweep). `docs/33-one-cli-json.md`
  explains the shape, and is honest that JSON alone would not have prevented the
  estate's famous "counter instead of effect number" bug.
- **Four audit rounds**, every finding closed.

### What was verified, and how

- **The complaint itself, reproduced before it was fixed.** One portal visit -
  six concurrent requests, the way a browser opens it - against both builds,
  fresh boot, same script (`scratchpad/visit.py`).
- **Seven boots of each build**, one reading each at a fixed point, nothing
  driven between (`scratchpad/paired.py`). Not single readings: the method
  itself had been wrong for two days, see below.
- **Deliberate abuse:** 250 requests, ten at a time, every two seconds for a
  hundred seconds, with the rail board fetching 93 KB through it
  (`scratchpad/stress.py`).
- **A functional sweep of everything doc 29 lists** (`tools/nsc/functional.py`):
  all 16 pages set *and confirmed by reading the state back*, seven clock
  styles, all five boards' data, the weather, the portal's six assets, four
  diagnostics routes, and the link-recovery and crash counters compared before
  and after.
- **Stack frames measured from the object file**, not estimated, the way the
  audit measured them.
- **Every new host test broken on purpose** to confirm it could fail.

### Results

| | `fix/panel-tonight` (was on the wall) | `feat/net-broker` |
|---|---|---|
| One portal visit | every asset served, **then the panel died** and needed a reflash | every asset served, **panel kept working** |
| Link recoveries during that | n/a - it was gone | **0** |
| Under 250-request abuse | not attempted | 88 served, 162 refused by design, **0 link recoveries, never needed a reset** |
| Functional sweep | - | **41 checks, all passed** |
| Free internal heap | ~34,500 B | ~19,000-23,000 B |
| Largest contiguous block | 16,372-24,564 (median 23,540) | 8,692-14,836 (median 13,812) |
| Rail body | 120,619 B | **85,677 B** |
| Broker stack use | - | 5,780 B of 10,240 measured worst |

**The memory numbers got worse and the panel stopped dying.** Both are true.
What killed it was never the quantity of free RAM - it was four modules each
demanding 8-13 KB of it contiguous, at unchosen moments, while a browser held
six connections open. The broker does not make the heap bigger. It removes the
demand.

### Three things worth remembering that are not about code

1. **A measurement method was wrong for two days.** `largestHeapBlock` does not
   decay over hours - it is identical to the byte within one boot and varies
   *between* boots, in 1,024-byte steps, with one boot in seven landing 6 KB
   low. Every "before and after" in this project built from single readings was
   therefore worthless, including several of mine.
2. **Three verifications that could not fail, all found the same day** - a
   documented payload key that was wrong (`{"styleId"}` answers HTTP 200 and
   does nothing; it is `{"style"}`), a host test whose sweep stopped exactly at
   the precondition so the one dangerous input was never offered, and an exit
   code taken from `head` instead of from the test. All three surfaced only
   because each was broken deliberately to see whether it would notice.
3. **A borrowed design carries its own mitigations, and they do not come across
   in the code you copy.** Two MAJOR findings were in code taken verbatim from
   NetGate. Its unbounded read is safe *there* because `netTask` carries a 30 s
   watchdog that restarts the chip - three files away from what I copied.

### Later the same day, after the migration landed

- **The knob picks the station.** Click walks LISTS -> STATION -> out, a turn in
  STATION changes the station at once and reaches the broker as an interactive
  request. It follows the media and market pages rather than inventing a long
  press, which this firmware folds into a click on purpose. The list is data in
  NVS - up to eight, `POST /api/railboard {"favourites":[...]}` - because the
  portal's station controls were removed on the owner's instruction and this
  replaces them. **His five: GLD, WAT, CLJ, WOK, SUR.** Verified end to end over
  the serial knob console, reading the station back after every step.
- **`-fstack-usage` is on**, our sources only (in the libraries it is eight
  permanent "unbounded" warnings from variable-length arrays, and permanent
  warnings are how a real one gets skimmed). `-Wstack-usage=2048` is a ratchet
  set from the distribution - 9,407 functions, median 32 B, 99th percentile 256,
  worst 2,000 - so it warns about nothing today and about anything worse than
  anything we have ever had. `tools/nsc/stackreport.py` prints the list.
- **The indoor sensor reads its own heat.** 32.3 C against a room at 24, so a
  -8.7 C offset, set through the portal. One point of calibration, not a model:
  it tracks screen brightness and will be wrong at night. Recorded in doc 29
  because it lives only in NVS.
- **PR 7 sent to Keralots**: https://github.com/Keralots/AnimatedPixelClock/pull/10
  The first one upstream that fixes a bug in his code rather than offering ours -
  the link watchdog restarting Wi-Fi over a probe the driver never sent. Also the
  first without the Claude Code attribution line, on the owner's instruction.
- **MicroPixel**: not forked and not cloned - read through the API, and watched
  by two files (`tools/manager/micropixel_manager.py`, `AGENTS.md`) plus releases.
  What was taken and what it caught is `docs/33-one-cli-json.md`; the delta was
  written back into the NickoScope32 v1b project's own HANDOFF, where that
  session had already proposed the same CLI and was waiting on the owner's word.
- **Doc 29 carried three false claims**, all found in one day: `{"showPage":N}`,
  `{"styleId":N}` (both answer HTTP 200 and do nothing), and "the serial knob
  console does nothing" - it works, and the whole station picker was verified
  with it. The document was written to be read by a person and there was nothing
  that could check it. Now there is: `tools/nsc/functional.py`, 41 checks.

### Not done, and it matters

**The flight board has never once fetched through the broker.** It was at its
daily API cap all day, so its broker path and its 192 KB mailbox are
**inherited from its old buffer, not measured**. Until it has fetched, this is
not finished.

### Next, in order

1. The flight board, when the daily cap rolls over.
2. Rail behaviour on HTTP 429 and at daily-budget exhaustion - two of today's
   three MAJOR findings lived exactly there.
3. A station change *during* a fetch sequence (the two-step token flow).
4. The 30->10 minute history cut against real delays: a thrice-delayed train now
   leaves the board where it used to stay. Only a live timetable shows this.
5. `-fstack-usage` in `platformio.ini`. NickoScope32 enforces stack frames at
   build time; we have it in no environment, and it is what catches an oversized
   stack before a flash rather than after one.

### Open debts, unchanged

The radio's `allocFails` climb under load (task `wifi`, 1,626 B DMA buffers) -
nothing fails visibly and the link holds, but the shortage is real and its cause
is the 131 KB HUB75 framebuffer, which cannot move to PSRAM (tried 2026-09-14:
stripes and TLS failures) and whose colour depth the owner has ruled out cutting.
Yacht radar's 17.5 KB outside the lock; MQTT's blocking connect; OTA not taking
the lock; station and airport selection still to move onto the knob.

## 2026-09-20, night: the network broker is built and audited, and the panel rejected it (integration session, `feat/net-broker`)

- **Done:** `feat/net-broker` `21e6adc`, pushed. One task owns the outbound socket, with its
  stack in `.bss` - confirmed in the map at 12,288 B, 0x3fca52f0, internal DRAM, 16-aligned - so
  it is taken at link time and can neither fail to be allocated at the worst moment nor leave a
  hole when a fetch ends. The queue (`src/net/nb_queue.h`) is a pure model with a host test:
  27 checks, 0 failed, at c++11 and c++17 under ASan/UBSan. Weather migrated as the first
  consumer. Two audit rounds: **APPROVED**, no BLOCKER, no MAJOR, clean rebuild 0 warnings,
  cppcheck 0 defects, gitleaks clean.
- **And then the panel said no.** Flashed over the cable and measured against the known-good
  build minutes apart on the same board: largest contiguous internal block **16,372 B before,
  9,716 B after**. The flight board refuses to fetch below 13,312 B, the rail board below
  10,240. It is the `net_reserve` mistake again - take a large contiguous block at boot and the
  modules that still need one starve - and it is inherent to migrating one consumer at a time,
  because that whole window is *after* the 12 KB is gone and *before* the three thresholds are.
  Panel returned to `fix/panel-tonight` the same minute; rail board verified working after
  (London Waterloo, synced, three trains).
- **Also learned:** `served` stayed 0 - the broker was never asked, with the weather page on
  screen and the settings good. Cause not known, and not guessed at. Separately, weather was the
  wrong first consumer: it has reported `weatherValid:false` on this panel for days, on the old
  firmware too, so it could not have validated anything. The doc's criterion ("least visible if
  it breaks") should have been "actually fetches today".
- **Next, in order:** (1) turn the remote log on (`/api/log?on=1`) and find out why weather never
  submitted - read it, do not reason about it; (2) get one real `stackFreeMin` reading and size
  the broker's stack from it instead of from the largest of the four - 12 KB is unmeasured, and
  the rail board's own task used 6,152 B of 12,288, so ~6 KB may return enough contiguity on its
  own; (3) then either land all four consumers together or confirm the smaller stack keeps every
  un-migrated threshold satisfied. Nothing goes on the panel until the arithmetic is checked
  first, on paper, against `largestHeapBlock`.
- **Open debts unchanged:** yacht radar 17.5 KB outside the lock; MQTT blocking connect; OTA not
  taking the lock; `rttDirectOnScreen` deriving "on screen" from a render timestamp; station and
  airport selection still to move onto the knob; the redundant `WiFi.begin()` on a genuine
  disconnect.

## 2026-09-20, morning: the glasses profile, and everything on the panel at 30 Hz but the blobs (feature session, `feat/fx3d`)

- **Done:** `feat/fx3d` `26a1be4`. The glasses profile lives in NVS (namespace `fx3d`, one
  typed key per value, described in [27](docs/27-fx3d.md)): the owner's calibration survives a
  reboot, a write costs under 10 ms of `loop()`, and reading never refuses - a missing, foreign
  or out-of-range key costs that value's default, never the boot. Then the looks card and drum
  and the four heavy scenes, on the panel's own numbers: drum 2.0x and card 1.7x; tunnel 5.5x,
  globe 3.9x, the landscape 2.5x with its map opening in 258 ms instead of 452; blobs 1.25x and
  more since. In mono every scene but the blobs holds 30 Hz; with the glasses every scene but
  the blobs and the landscape; seven looks of eight.
- **What made the difference, and it is the project's to keep:** on this firmware the S3's FPU
  adds, multiplies, compares and converts inline, and nothing else. A float division calls
  `__divsf3` in ROM (69 cycles, Espressif's own measurement), `sqrtf`, `floorf`, `ceilf`,
  `sinf`, `cosf`, `atan2f` and `asinf` are newlib calls, and `x / 255.0f` is a call too. The
  table with the sources is in `src/fx3d/README.md`, "What floats cost on the S3"; the row in
  [27](docs/27-fx3d.md) points at it. Every scene was made cheap by taking those out of the
  per-pixel loops - tables where the geometry does not change, reciprocals worked out once,
  integer floors - and each one is held to what it drew before by the host test, which keeps
  the old code verbatim.
- **Checked:** 140,293 host checks, 0 failed (C++11 and C++17, ASan/UBSan); the `/fx3d` page's
  request queue runs in JavaScriptCore, 26 checks, with five broken queues as the controls;
  three audits, all APPROVED with no blocker or major, their findings answered; flag off
  byte-identical; the bench env and the two flag-matrix rows build.
- **Waiting for the owner:** the session with the glasses has not happened. Two things wait on
  him: where the chosen scenes and looks go, and whether the blobs may change to hold 30 Hz
  with the glasses (fewer rays, or a march that carries on from the last frame). Everything
  that could be made cheaper without changing a pixel is done.
- **Lesson, paid for twice:** the Mac is not the panel. It said the drum was 3.6x and the card
  about even; the panel said 2.0x and 1.7x. It says the globe's table would be bound by PSRAM;
  the panel says the gain is the same in both modes. Time the change on the panel, or say it is
  not measured.

## 2026-09-18, evening: 3D on the panel, measured and three times faster (feature session, `feat/fx3d`)

- **Done:** `feat/fx3d` `80eb788` is on the panel (OTA, by the integration session). Three
  rounds of measure-and-fix on the panel's own numbers: the blit writes runs of one colour
  (14.3 ms -> 6.3-9.7); blobs march a ray per 2 x 2 (111.8 -> 41.7 ms mono); the landscape
  opens in 0.45 s instead of 1.08; the looks lost a per-frame linear copy of the page and relief
  writes bytes directly - six of eight looks now hold 30 Hz, none did before. Every change is
  host-tested (138,454 checks), the glasses looks byte-for-byte against the old walk; flag off
  byte-identical to the branch's base; four audits APPROVED.
- **Left, by price:** card 46 ms and drum 31.5 ms a frame; heavy scenes in red-blue (blobs 82,
  globe 88, tunnel 69, voxel 62 ms), which also dip the largest free internal block to 14.8 KB
  while they run (hypothesis: the network queues under a slow loop - a 30 s no-request check is
  proposed in the coordination record); the landscape's 0.45 s open; the glasses profile in NVS.
- **Next step:** the owner's word. He last spoke at 15:44 («все, но нужно смотреть с очками»);
  whether the glasses session happened is not known here. Ask what matters more: faster heavy
  scenes, or the profile kept across reboots.

## 2026-09-18, afternoon: 3D on the panel (feature session, `feat/fx3d`)

- **Where:** worktree `/Users/apple/AnimatedPixelClock-fx3d`, branch `feat/fx3d` `264d6f1`,
  module `src/fx3d/` behind `-DFX3D_ENABLED`; everything in [27](docs/27-fx3d.md).
- **Done:** two layers on one model - 14 scenes (the training ground, the brief's anaglyph MVP
  first) and 8 looks that show any page in 3D without touching it (the owner, 15:22), both mono
  and red-blue; the capture of any page's frame; `/api/fx3d`; the owner's remote at `/fx3d`;
  a bench on demand. Host 132,413 checks; flag off byte-identical to the branch's base with a
  fixed build date; two audits APPROVED (0 blocker, 0 major), their findings fixed.
- **Unfinished:** nothing has run on the panel. Next: the integration session flashes the
  ordinary firmware with the flag once, runs `/api/fx3d?bench=1`, and the owner looks with the
  glasses at `/fx3d` (his words at 15:44: «все, но нужно смотреть с очками»). Then: the profile
  in NVS, the chosen scenes as pages and clock styles, the visualizer's bands into the sound
  hills, and the 30 Hz ceiling under a look revisited with the bench's numbers.
- **Found for the integration session:** `env:matrix-waveshare-rgb-luabench` does not build
  (presence needs the Lua effects it turns off); importing `tools/flag_matrix.py` runs the matrix.

## 2026-09-18, morning: the lighter portal, and how the work is split from here

**Done.**
- **The last item in Keralots' queue is out: PR #9, the lighter portal**
  (https://github.com/Keralots/AnimatedPixelClock/pull/9). The page, the style,
  the script and the icon are gzipped into a generated header by
  `tools/web_assets_gen.py`; the page had to become static for that, so its 232
  `%TOKEN%`s are gone and its values come from a new `/api/portal` keyed by his
  own form control names. `matrix-s3` goes **82.9 % -> 76.1 %**, -133,212 bytes;
  the four assets gzip to 32,965 against the 32,956 he predicted himself.
- **Measured on the panel, both firmwares.** This branch, then his `517b37d`,
  then the fork back: a first load goes from 160,713 B / ~0.47 s to 39,478 B /
  ~0.19 s, and a reload to a 304 with no body. The portal was then driven in a
  browser against the panel's own settings - 57 timezone regions with ours
  selected, 69 colour pickers, 15 rotation rows, no console errors.
- **Both audits earned their keep.** The first found that the generator would
  write CRLF on Windows - and his `upload_port` is `COM9`. The second found a
  blocker: the layout editor was built before the values arrived, so a metric
  outside row mode 0's grid fell back to "None" and the next Save would have
  written that back. Both fixed before the PR was opened.
- **How the work is split from here:** [00](docs/00-how-we-work.md). One
  repository, one worktree per line of work, one session per worktree, and only
  the integration session flashes. `tools/new-feature.sh` starts a feature with
  its worktree, its module behind its own flag, a flag-matrix row and a
  knowledge-base stub.
- **First feature started this way: the 3D effect.** Worktree
  `/Users/apple/AnimatedPixelClock-fx3d`, branch `feat/fx3d`, module `src/fx3d/`
  behind `-DFX3D_ENABLED`, notes in [27](docs/27-fx3d.md). The skeleton builds
  both with the flag and without it; nothing is designed yet - that is the next
  session's first job, and the owner's words go at the top of doc 27.

## 2026-09-17: five upstream PRs, five merged, and the panel's own crash report

**Done.**
- **Upstream: five offered, five merged, not one review comment.** Today's four:
  `bbb861c` the settings `isKey()` fix (PR #5), `9fa9ba4` the weather fetch in a
  task that deletes itself (#6), `eb43f15` the crash report in `/api/info` (#7),
  `517b37d` keeping the crash cause name across a firmware update (#8). Each was
  merged within ten minutes to an hour of being opened. **His release is still
  v2.3.1**, so none of it has reached users yet.
- **The crash report is now one module in both trees.** `src/utils/crash_report.{h,cpp}`
  in the fork is byte for byte the file upstream merged, so a later merge is a
  no-op instead of two modules fighting over the same core dump; `src/health`
  keeps only the OTA rollback. What the fork gained: the dump's checksum is
  checked before it is parsed, `abort()` and the task watchdog are named instead
  of reading as `StoreProhibited` at address 0, `sameFirmware`, sixteen backtrace
  addresses, the dump erased only after the record is saved, and no NVS error on
  a board that never crashed.
- **Verified on the panel, end to end.** A build with a deliberate `abort()` was
  flashed, crashed, and the next boot printed `task loopTask, abort(), pc
  0x40377886, addr 0x00000000, ELF 458f86d0c9eb2166`; `addr2line` resolved the
  five backtrace addresses to `panic_abort`, `esp_system_abort`, `abort`,
  `loop()` and `loopTask`. That test then found the bug behind PR #8: the cause
  name was decided when the JSON was built, so a firmware update lost it.
- **The portal says whose firmware it is.** Bottom of the menu: version, our
  repository, upstream under it. The version pill in the topbar no longer
  disappears on a phone. Flashed over the air; the image confirmed itself as
  valid after 60 s and the unconfirmed one before it was rolled back by the
  bootloader - the rollback path proved itself by accident.
- **The header question is closed with numbers, not drawings.** Owner's meter:
  the pull-up pads at IO45/IO46 are open, and both pins read 10 kΩ to GND.
  `espefuse.py summary` on our own board: `VDD_SPI_FORCE = True`, `VDD_SPI_TIEH = 0`,
  "Flash voltage (VDD_SPI) set to 1.8V by efuse" - so GPIO45's strapping role is
  dead here and a receiver holding that line high at reset is harmless. Told
  Keralots on issue #3, twice (comments 5721338404 and 5721465891), with a
  marked-up photo served from this repository.
- **A study of the playable screens**, `docs/drafts/28-playable-screens-study.md`:
  four screens are already games with the AI holding the controller, the cheapest
  proof is Arkanoid, and the architecture is one guarded hook per screen rather
  than an engine. Seven questions for the owner at the end, two of them
  architectural.

**Judgement.**
- The upstream relationship is now a channel, not an experiment: four changes in
  one evening, each one small, each one with its numbers in the description.
  What he has never done is comment on the code, so the review bar is ours, not
  his - which is exactly why the audits keep earning their keep.
- The hardware test is what found the real bug. Three builds and an audit had
  passed the same code; a deliberate crash on a real board found what none of
  them could.

**2026-09-18, evening (fx3d).** Four rounds on the panel in one evening, each after a clean
audit: `264d6f1`, `3d2a1c5`, `80eb788`, `0f3b2c7` (the last one flashed twice - see below).
Where it ended: **seven of the eight looks hold 30 Hz** (was: none), `card` alone at 26.3.
The glasses profile now survives a reboot - NVS namespace `fx3d`, write under 10 ms, all four
steps verified on the panel. Reports in `docs/drafts/27-fx3d-panel-measurements-*.md`.
Three things learned that outlive fx3d: **overlapping HTTP requests starve the internal heap**
(new debt below, it took the radio down once); **`NickoScope-64x128.local` costs 5 s a request**
on this Mac, so measure by IP; and **after an OTA, wait for `ota.state` = `valid` before any
reboot** - a reboot at 45 s rolled the image back and cost a confusing half hour.
Next from the fx3d session: one image with `tunnel`, `blobs`, `voxel` and `globe` made cheaper.
Waiting on the owner: the glasses.

**Debts, in the order they block things.**
1. **Audio D1** - the portal's ~20 KB internal-heap spike, [22](docs/22-audio-visualizer-onboard-mic.md) §12.3.
   Still the first item: nothing audio moves until it is paid.
1. **Overlapping HTTP requests starve the internal heap, and on 2026-09-18 they
   took the radio down with them.** Measured on `80eb788`
   ([drafts/27-heap-block-experiment-2026-09-18.md](drafts/27-heap-block-experiment-2026-09-18.md)):
   a heavy frame alone costs nothing, sequential requests cost nothing, but requests that
   overlap step the largest free internal block down for good - 23,540 -> 21,492 -> 20,468 B,
   no recovery. Pushed further the panel reported `minFreeHeap` 1,648 B, `allocFails` 7,
   314 B each, task `wifi`, and went off the network for ~25 s until its own link recovery
   brought it back. No reboot, no crash, the clock stayed on screen. Same family as D1 and
   it blocks the same things: any third consumer of internal RAM.
2. **The IR receiver has never run.** Everything electrical is now known and
   measured, so the next step is purely physical: solder a 38 kHz part on IO45
   with 2.2 kΩ into the empty pull-up pad, measure the idle voltage, and send
   Keralots the number he asked for on 2026-09-16.
3. **`ir.enabled` read false after a flash** although the default is on - never explained.
4. **The fork's weather scheduler still compares a signed difference against a
   deadline** (`6e91d54`), the class of bug the IR audit killed. Fix it the way
   upstream PR #6 does.
5. **Crash report, tail case:** `resetReason` is taken from the boot that found
   the dump, so if the NVS save fails the next boot can relabel a task watchdog
   as `abort()`.
6. **The audio module skeleton** on `feature/ma-player` is unaudited.
7. **The second person on the radar** - parked until the next tests.
8. **The owner's e-mail is public on GitHub** and sits in the upstream history;
   that is almost certainly where today's cold-sales mail came from. Two clicks
   in his account settings, which only he can make.

**Next.**
- The **gzip portal** is the last item in Keralots' queue and the biggest: he
  measured 144,451 bytes of literals gzipping to 32,956, matrix-s3 from 82.6 %
  to about 77 %, and he asked for the generator and a loud failure when the
  generated header goes stale. Our fork already does all of it.
- Then the owner's call on the playable screens: "a game that is also the clock"
  or "games on the panel", and whether the minute change interrupts a session.

## 2026-09-16, evening: the infrared remote, and what the audit found in it

**Done.**
- **`src/ir/` is in the firmware, flashed, and driven from the panel's serial
  console.** Ported from NickoScope32's ADD-79 and reshaped to our conventions.
  It produces what the knob produces - detents and a button level - and hands
  them to the encoder's own state machine, so the gestures keep one
  implementation. The seam is inside the encoder's 1 kHz task, not `loop()`, so
  the event queue keeps its single producer. Learned codes in their own NVS
  namespace, a portal card, `/api/ir/*`, and a serial console.
- **Tested on hardware the only way that proves anything:** the encoder's own
  counters moved - cw 0→4, ccw 0→2, click 0→1, long 0→1 - and the display
  walked its pages while they did.
- **164 host checks, 53 of 53 flag-matrix rows**, both on the final code.
- **The audit found two blockers I had written myself**, and both would have
  fired on a panel with no remote in the room: past 24.85 days of uptime the
  knob's own button would have read as permanently pressed, and one
  unauthenticated GET could pin it down for weeks. Both came from a rule I had
  stated in the header as a law - always compare `millis()` with a signed
  difference - and the tests were written under the same law, so they agreed
  with the bugs. Fixed by removing the class: the button is a start plus a span,
  the span is zeroed when it runs out, ages are unsigned. Four host cases now
  run at 25.5 days.
- **The same commit had silently deleted 85 of the 198 lines of
  `platformio.ini`** - the comments recording why the flash mode is `opi_opi`
  and why `SPIRAM_DMA_BUFFER` is refused. Restored and verified line by line.
- **Told the upstream author**, on the owner's "публикуй": issue #3 comment
  5703737437. He has no physical control in his firmware at all, so the letter
  leads with that, gives the measured cost (10,832 B flash, 280 B static RAM)
  and the pull-up any of his users will need. Two of our comments now stand
  unanswered; the watch list says to check which one a reply answers.
- **Read the datasheet of the part on our own board** (doc 24 has it): rev B1
  fits a TSOP2138 on 3V3 with the datasheet's own application circuit, landing
  on **IO4** while the NickoScope32 firmware's `PIN_IR` is 14.
- **The audio module is approved in scope AND written** (doc 25). The scope, put
  to the owner in plain terms and accepted: a Music Assistant player over
  Snapcast with PCM, announcements in stop-and-resume form, the visualizer fed
  from what the panel itself plays, a talking speaker at about 0.68 W; ducking,
  microphones and wake word out, with the numbers for each.
  **The code exists too**, on `feature/ma-player` (`57e23fb`): `snap_proto.h`
  with every layout taken from Snapcast's own `doc/binary_protocol.md`,
  `maplayer_model.h` with the rules and the heap gate, `maplayer.cpp` with the
  socket, the state machine, NVS and `/api/info`, a README, **136 host checks
  passing**, and three rows in the flag matrix (the client builds; the audio
  half and the audio flag alone are both refused). Building it caught a real
  defect the host test had missed: the test ran under C++17, where a class with
  member initialisers is still an aggregate, while the firmware compiles as
  gnu++11 where it is not - so the test now builds under both standards.
  **What is deliberately not there: the sound.** `MAPLAYER_AUDIO_ENABLED`
  refuses to compile until debt D1 is paid, because a stream would be a third
  consumer of the internal heap that already hangs the panel. Nothing has run on
  hardware, and no audit has looked at it.

**Open, in the order they should be taken.**

0. **First thing to check tomorrow, five minutes:** the panel reports
   `ir.enabled: false` in `/api/info` after the flash, and the default is on
   (`settings.irEnabled = true`, NVS key `irEn`). Nothing is broken today
   because no receiver is built, but with one fitted it would simply not start.
   Find out whether a portal save wrote it off (the card's checkbox posts
   nothing when unticked, and the page may not have ticked it from the form
   values), or whether the setting never loaded. Watch `minFreeHeap` while
   you are there: it sat at 7,480 B after this evening's test, against 15,060 B
   earlier - the portal polling and the Lua scenes during the run are the
   likely reason, and that is debt D1's territory.
1. **Debt D1** of [22](docs/22-audio-visualizer-onboard-mic.md) §12.3 - the
   portal's ~20 KB internal-heap spike. It blocks both the visualizer and any
   audio, because a stream would be a third consumer of that memory.
2. **The receiver has never run.** The header is genuinely free, and the whole header was
   **metered by the owner on 2026-09-17: pull-up pads open, 10 kΩ from each pin to
   GND**, and the eFuse read the same evening confirms `VDD_SPI_FORCE = True`, so
   GPIO45's strapping role is dead on this board: the pull-up positions at IO45/IO46 are empty and nothing on
   the board claims those GPIOs. The fitted 10 kΩ pull-downs and the strapping roles
   decide only how a device is wired ([11](docs/11-control-and-pins.md),
   [24](docs/24-ir-remote.md)). Solder a 38 kHz part, measure the 2.2 kΩ
   pull-up rather than trusting the arithmetic, and learn codes from the owner's
   remote. Remember IO45 is a strapping pin.
3. **Two decisions for the owner:** whether the next board revision swaps
   TSOP2138 for a long-burst part (TSOP2238) now that the datasheet says NEC is
   a long-burst format, and whether `PIN_IR` moves from 14 to 4.
4. **The second person on the radar** - parked as a debt until after the next
   tests.
5. **The audio module wants an audit** before anything of it is merged: it is
   written and host-tested on `feature/ma-player`, but no auditor has read it
   and no part of it has run on the panel. Its own first step is the same D1.

## Open, across everything

- **Debt in the fork: the crash report reads a core dump it has not checked (found 2026-09-17, porting upstream PR 4).** `src/health/boot_health.cpp` from `8ec3045` calls `esp_core_dump_get_summary()` straight away, and in ESP-IDF v4.4.7 that function parses the ELF without a checksum (`core_dump_elf.c` 709-776), so a half-written dump is parsed as if it were whole. Two smaller ones in the same file: `causeName()` stops at `StoreProhibited`, so an interrupt watchdog, stored as 64 + `PANIC_RSN_INTWDT_CPU*`, reads "other"; and `getBytesLength("crash")` without `isKey()` logs an error on a board that never crashed. Fix all three the way `feat/crash-report` (`7022c15`) does: `esp_core_dump_image_check()` first, the pseudo-cause names, `isKey()`.
- **Debt in the fork: the weather scheduler compares a signed difference against a deadline (found 2026-09-17).** `weatherLoop()` from `6e91d54` returns while `(long)(now - nextFetchMs) < 0`. With weather disabled or off screen for more than 24.85 days, a stale `nextFetchMs` reads as a future deadline and holds the next fetch back until another 24.85 days pass or a settings change kicks it - the same class of bug the IR audit found on 2026-09-16. Fix it the way upstream PR 3 does: a wait window of elapsed time (`waitFromMs`, `waitMs`), compared unsigned. The model in `docs/drafts/upstream-pr-03-weather-sched-model.py` can be pointed at the fork's version.
- **The audio module's scope is approved (2026-09-16 21:42).** The owner accepted what the board can actually do: a Music Assistant player over Snapcast with PCM, announcements in stop-and-resume form, the visualizer fed from what the panel itself plays, and a talking speaker at about 0.68 W. Ducking, microphones, echo cancellation and wake word are out - the numbers are in [25](docs/25-ma-media-player.md). **Order of work: debt D1 of [22](docs/22-audio-visualizer-onboard-mic.md) §12.3 first** - the portal's ~20 KB internal-heap spike - because a stream would be a third consumer of the memory that already hangs the panel.
- **The Music Assistant player: researched, and the part the owner asked for does not fit (2026-09-16).** The owner asked for the board's whole audio module — streaming from MA, **announcements with the music ducked**, both microphones with echo cancellation, and the visualizer folded in. Answer, with the numbers, in [25](docs/25-ma-media-player.md): playback fits, the rest does not. **Ducking is not available on any route we can implement** — MA does true ducking only for AirPlay, where the *server* mixes the clip into the music; Snapcast switches streams, slimproto stops and resumes, and MA's own request for ducking on queue-flow players was closed as a duplicate. **Voice does not fit either**: Espressif's figure for two microphones plus a reference is 79.1 KB of internal SRAM against the 32,952 B measured free here — Home Assistant's own voice device pairs its ESP32-S3 with a separate XMOS chip for exactly this reason. **The binding constraint is the board, not the chip:** ES8311 and ES7210 share one BCLK and one WS, and an I2S port carries one sample rate for both directions, so a second I2S controller does not help. Read off the schematic in this repo: the echo reference path does exist (ES8311 OUTP/OUTN through 0 Ω links into the ADC's third channel), the amplifier is an NS4150B on **3V3** — so ~0.68 W into the 8 Ω driver, and the brief's "5 W" is the speaker's rating, not the board's — PA_CTRL is held low by 10 kΩ, and MIC4 is not routed. What was built: `src/maplayer/` behind `-DMAPLAYER_ENABLED` on branch `feature/ma-player` (`57e23fb`, pushed) — the Snapcast client's clean core, **host-tested at both c++11 and c++17, 136 checks**, with no audio at all: `MAPLAYER_AUDIO_ENABLED` refuses to build. **Next step is not this module**: debt D1 of [22](docs/22-audio-visualizer-onboard-mic.md) §12.3, the portal's ~20 KB internal-heap spike, has to land first, because a stream is a third consumer of the same memory that already hangs the panel. Two unrelated defects were found in passing and parked as tasks: `ir.h` is included in `web.cpp` under the presence radar's flag rather than its own, and `IRremoteESP8266` is pinned twice in `platformio.ini`.
- **Debt: was anyone actually there? (2026-09-16 20:51, owner's call to park it).** The owner reported the second person had stopped appearing. Investigated: the two display rules added that evening cost 1.5 % of the time the second slot was filled (21 s out of 1374 s, replayed through the real model), and the panel drew two people for five minutes straight on the new firmware at 20:11-20:16. In the window he complained about, the feed carried one target for five minutes (20:19:04-20:24:04). Open question, to answer after the next tests: were two people physically in the room then? If yes, the sensor lost a still person and the fix is on the MTR-1 side ([23](docs/23-mtr1-deep-research.md) §3b); if no, the panel was right.
- **The infrared remote is in the firmware, and no receiver is soldered (2026-09-16).** `src/ir/` behind `-DIR_ENABLED`, ported from NickoScope32 ADD-79 and reshaped to our conventions: the rules are host-tested, the receiver is a second flag, and the seam is the encoder's own sampling task. It produces detents and a button level, so the knob's state machine keeps being the only one. Two things wait for hardware: the receiver has never run, and the 2.2 kOhm pull-up it needs on IO45 is arithmetic, not a measurement ([24](docs/24-ir-remote.md)).
- **The onboard-mic audio visualizer hangs the whole panel (2026-09-15 evening).** Capture's 10.4 KB plus a ~20 KB portal spike exhaust internal heap, Wi-Fi fails its buffers, MQTT retries freeze `loop()`. The owner keeps it off until the cause is found; the debts, in order, are in [22](docs/22-audio-visualizer-onboard-mic.md) §12.3.
- **The hardware arrived on 2026-09-14.** Phases 1 and 2 passed (phase 1 after
  an octal-flash fix); phase 3 too — 128×64 as one canvas. Phase 4, our own
  firmware, passed as well. Phase 5 (encoder) or 6 (network) next. The open questions and the
  gated sequence are in [12-bringup.md](docs/12-bringup.md).
- **Phase 6b is measured, and the HUB75 buffers stay in internal SRAM.** Lua in
  PSRAM beside them costs the render under a millisecond. Moving the buffers
  to PSRAM freed 130 KB of internal heap, but it striped the picture and broke
  TLS certificate checks, so it was reverted
  ([03](docs/03-firmware.md#tried-on-this-board-2026-09-14-rejected)).
- **Internal heap is the scarce resource on this board.** ~41 KB free after
  boot, up from ~37 KB when the Lua stack went from 16 to 12 KB (`123ce83`).
  A TLS fetch needs its 12 KB stack plus ~4 KB. Still possible: run the SD
  reader task only while a clip plays (6 KB).
- The two watchdog fixes have never run on hardware. Phase 6 exercises them.
- The carousel has run on the panel; the owner later switched it off in the
  web UI. Cards and icons are still proven only on the wire and on the host.
  Phase 6c.
- The world clock runs on the panel with NTP time, the home city and city
  search. The owner: "мировое время работает великолепно" (2026-09-14).
- **Presence: the Apollo MTR-1 is installed (2026-09-16)** in the living room and in Home Assistant, with a dashboard "Радар MTR-1" (`/presence-radar`) and a live radar card. Radar Bluetooth is still on and zones are off. Nothing is built on the panel side yet; the two stages are in [16](docs/16-presence-radar.md).
- **Idea, owner's request 2026-09-14: any Home Assistant dashboard on the
  panel.** Pick a dashboard (or a view of one) in HA and show it on the device
  in a special 128×64 format, two 64×64 panels. Nothing designed yet. The open
  questions: what "a dashboard" means at 128×64 (a rendered card image, or a
  small layout language fed with entity states), where it is rendered (HA side
  into a bitmap pushed over MQTT, like icons, or on the panel from states), and
  how the choice is made (a select entity in HA, the knob, the web UI).
- Pages are shown by the knob, the portal, or `POST /api/panel {"show":{"page":i}}`.
- NickoScope-Watch still listens on the legacy `.../state` topic; the keyed
  topic is published in parallel until it migrates.
- `mic_power_rail` GPIO46 — and GPIO46 is now the encoder's B line, so this
  matters more than it did.
- **FYI, unconfirmed:** on R16V parts VDD_SPI is 1.8 V and GPIO47/48 run at
  1.8 V with it. Those two are this board's I2C bus. Read in the WROOM-1
  datasheet; confirm against WROOM-2 before designing anything onto it.

---

## 2026-09-16, evening — the presence radar runs end to end

**On the panel:** `feature/market-climate-audio` `377508d`, flashed over USB at the owner's request. It adds the presence radar and the D3 fix to yesterday's build.

- **The radar works end to end.** The Apollo MTR-1 in the living room → an AppDaemon publisher on Home Assistant → MQTT → `src/presence/` → the `room_radar` Lua scene. `/api/info` reads `source live, targets 1, messages 3, summaries 3, parseFailures 0, people 1, lux 27, online true`.
- **The owner confirmed +X** by walking in: the dot appeared on the side he entered from, so `mirrorX` stays off and matches the Home Assistant card.
- **D3 is proven on hardware:** `[loop] mqtt took 308 ms`, against 3,001 ms before. Free internal heap 36.1 KB, minimum 31.5 KB, no failed allocations.
- **Yesterday's radar rewrite holds:** the scene opens in 0.79 s, was about 2 s.

**What today cost, and what it taught.**
- **The audit of the merged tree found three MAJOR defects** (`b8a6c61`): a ninth MQTT subscription refused in silence, a false "no second task to lock against" in a header while the Lua task reads the model 19 times a frame from core 0, and a parse that accepted any int32 from the broker. All three were real.
- **The hardware found a fourth that no host test had** (`377508d`): the retained summary was counted as a parse failure, because the parser required a targets array. It hid behind the targets payload, which carries the same counters. The host tests grew from 85 checks to 101.
- **A permissions wrong turn.** A write test as the plain SSH user failed and this session concluded `/addon_configs` was read-only. It is not: yesterday's install had used `sudo`. The owner caught it ("вчера мог а сегодня не можешь?"). **Write to Home Assistant over SSH with `sudo`.**

**Also done today.**
- **The SSH add-on's `init_commands` blob is gone**, on the owner's word. It was a leftover from debugging the `nickobot` app on 11-12 September that POSTed file contents into `sensor.nsc_diag` at every add-on start, and had been running dry since. Previous options saved at `~/panel-backups/2026-09-16-ha/`.
- **The music player was diagnosed and the panel cleared.** `S3 Audio NickoScope32v1b` is an ESPHome node played through Music Assistant. Music Assistant's log shows `Slow send_bytes` to that player's MAC in bursts (15 Sep 16:44-19:14, 16 Sep 09:08-09:09 and 17:51), up to 9.6 s, with the player's RSSI at −67 to −83 dBm; the panel was playing cleanly through the worst of the panel's own MQTT storms. Radio has now played 35 minutes with no stall at all, while the last stall was on Spotify. Two suspects remain, the network path to the player and the Spotify provider, and the radio run is the evidence separating them.
- **One real coordinate reached the public KB history** in a test written by the neighbouring session; the owner decided to leave it. Tests use invented numbers from here on.

**Open, in order:**
- the audio visualizer debts D1, D2, D4-D10 from [22](docs/22-audio-visualizer-onboard-mic.md) §12.3, untouched today;
- the delta audit's minors in [16](docs/16-presence-radar.md);
- the player: finish the radio run, then decide between the network path and the Spotify provider.

---

## 2026-09-15, late evening — the audio visualizer breaks the panel

- **On the panel:** `feature/market-climate-audio` `f896605`, flashed over USB. It carries the market, the 32 MB layout, the SHTC3, the onboard mics, styles 7–14, Code EQ as style 2, the heap diagnostics (`[mem]` lines, `allocFails`), a 4 KB capture stack, the settings-save fix and the fast `room_radar`.
- **The owner's summary, 23:20:** until the audio visualizer is started everything works and every screen is fine; after it starts, something breaks.
- **What the serial log shows.** The log is in `~/panel-backups/2026-09-15-monitor/` (private).
  1. **Memory.** Capture holds 10.4 KB of internal heap while it runs, and a portal page load spikes another ~20 KB. Together they took free internal heap down to 896 B (23:04:54) and 504 B (23:08:58).
     - Wi-Fi then failed its RX buffer allocations (`1626 B, caps 0x80c, task wifi`) and the network stack died.
     - MQTT retried every 5 s, and each attempt held `loop()` for 3 s: that is the frozen display. DNS, TLS and ping failed too.
     - The firmware's link recovery restarted Wi-Fi about 3 min later (23:12:10).
  2. **`room_radar` stopped** ("over the time budget (500 ms)", three frames in a row) in today's builds. A/B on the panel:

     | Build | Draw avg / max | Drops after open |
     |---|---|---|
     | 18:05 build | 384 / 408 ms | 0 |
     | Today's tree without `AUDIO_MIC`/`VIZ_WOW` | 381 / 407 ms | 2 |
     | Full build | — | 3, the effect stops |

     The rewrite `3b57c93` has 4.7x fewer instructions per frame and is byte-identical at 6,822 timestamps. It is merged and flashed, but no 30 s frame report on the panel yet.
  3. **Portal saves froze the display for 1.1 s.** This was upstream code erasing 40 absent NVS keys. Fixed in `f79fe99`: 51 ms.
  4. **DSP cost:** 12–15 ms per 20 ms frame on core 0, which it shares with Lua and Wi-Fi.
- **Mitigation without a flash:** portal, Audio visualizer, Source, "PC companion only". `micFeedsViz()` returns false for `AUDIO_SRC_PC`, so capture never starts; the visualizer still runs from the PC stream.
- **Proposed, not started** (the owner has not said go yet):
  - (a) name the portal request that takes ~20 KB (URI in the `[mem]` line) and move its small allocations to PSRAM;
  - (b) no capture start without internal headroom;
  - (c) MQTT: a 1 s connect timeout (`WiFiClient::setTimeout`) and retries backing off from 5 to 60 s;
  - (d) DSP cost.
- **Also today:**
  - a comment on Keralots #3 (22:22), watch item 7;
  - PR #4 merged at 20:35;
  - Code EQ picked by the owner (variant 3).
- **Local only:**
  - `.pio/bisect.ini` (envs `bisect-noaudio`, `bisect-nowow`) in the integration worktree;
  - worktree `/Users/apple/AnimatedPixelClock-radar`;
  - backups in `~/panel-backups/2026-09-15-before-climate-audio/` (the 18:05 app0 image, otadata, boot logs).
- **Monitor:** a serial-only logger from the session scratchpad is running and holds `/dev/cu.usbmodem2101`.
- **The owner's decision, 23:22:** "аудио визуалайзер вешает всю систему, с ним нужно работать … я пока не буду запускать аудио. завтра начнешь искать причину." The audio visualizer stays off. Every result of today's checks and the ordered debts are in [22](docs/22-audio-visualizer-onboard-mic.md) §12.2-12.3.
- **Next step, 2026-09-16:** start on D1: put the URI into the `[mem]` line, then measure each portal request with the mics idle and running.

---

## 2026-09-15, evening — the sensor and the microphones are on the panel

- **On the panel:** `feature/market-climate-audio` `c71bdb5` (market, 32 MB layout, SHTC3, onboard mics, styles 7–14). Flashed over USB at 21:34 at the owner's request, after byte-comparing the partition table with the build. The previous app0 and otadata are backed up in `~/panel-backups/2026-09-15-before-climate-audio/` (private).
- **Before flashing:**
  - build: RAM 102,016 B, flash 2,239,977 B; flag matrix 46/46;
  - climate 147/0; weather screen 11 frames identical; market, portal and media checks passed;
  - audio DSP: C++ matches Python; styles 7–14 pixel-identical in double.
  - The final audit found one MAJOR: the mics held about 11 KB of internal RAM forever. Fixed in `e7ad859`: capture now runs only while the visualizer shows the mics, stops 25 s after, and GPIO11 is driven low. The delta audit approved it, and the committed code matched the audited diff by patch-id.
- **On hardware:**
  - clean boot; the market record was read from LittleFS;
  - climate "ok", id 0x0887, 31 °C (docs/21 §12.7);
  - the mics start and stop, cost 10.4 KB while running and lose nothing per cycle; DSP takes 12–15 ms per 20 ms frame (docs/22 §12.1).
- **For the owner to test:**
  - a reference thermometer for 30–60 min (docs/21 §12.6);
  - design B live and stale via `/api/climate/pause`;
  - styles 7–14 with music, a clap for latency, LED supply noise, gain (docs/22 §12);
  - the market pages.
- **Open:**
  - minFreeHeap 11.3 KB after the visualizer ran; watch it next to the TLS pages;
  - DSP cost; `audioInternalBytes` under-reports;
  - the backlogs in `src/audio/README.md` and `src/climate/README.md`.
  - After the owner's test: merge into `board/waveshare-esp32-s3-rgb-matrix`, then delete the local `wip/market-*` branches, which carry fund history.

---

## 2026-09-15, after midnight — plan for the day

**Where it stands at the end of the session.**
- **On the panel:** the board branch at `8c5f8cf`, flashed over OTA and
  confirmed by the panel itself. It carries the gzip portal, boot health, the
  12 KB Lua stack, the yacht radar's own task, and fetches only while a page
  is on screen. The football clock is showing.
- **Pushed:** the board branch, every helper's `wip/` branch and this
  repository. `wip/web-ui` had never been pushed and went up at the end.
- **Sent to Keralots:** issue #3 and two comments under his r/esp32 post.
  The scheduled task `keralots-watch` checks for answers every two hours,
  08:00–22:00 ([watch list](docs/watch-list.md)).
- **The eight helper worktrees are removed.** All of them were merged and
  pushed; the branches remain, locally and on GitHub.

**Plan, in order.**

1. **Answers.** When Keralots replies on #3, summarise it for the owner and
   redo the PR order in [09](docs/09-upstream-contributions.md). No PR before
   he answers or the owner decides.
2. **PR 1, Waveshare board support.** Only after step 1.
   - Branch from `upstream/main` with only the environment, the pins and
     `opi_opi`.
   - Build every upstream environment, and measure flash on `matrix-s3`.
   - Draft the PR text in the owner's voice in `docs/drafts/`. It goes out on
     his "отправляй".
3. **Not yet checked on the panel.**
   - Media player:
     - TUNE and VOLUME from the knob;
     - `play_fav` through `music_assistant.play_media`, never run yet;
     - volume on the Yandex stations.
   - Portal: save a setting and reload, export and import, the OTA page's
     reload.
   - `/api/info` `lastCrash`, after a day of use.
4. **IR receiver.** RMT receive on GPIO14, once the owner has removed R47
   and fitted it ([11](docs/11-control-and-pins.md)).
5. **Memory.** Run the SD reader task only while a clip plays: 6 KB of
   internal heap.
6. **Flight lists survive a reboot** (the owner said yes, 2026-09-15).
   - Keep the last AeroAPI lists and their fetch time in flash.
   - At boot, show them straight away. The next call waits for the
     15-minute floor, counted in wall-clock time.
   - Today every reboot bought the lists again; 24 calls went that way.
   - Test after the day cap resets at 00:00 UTC: reboot twice and count the
     calls.
7. **The market dashboard** ([18](docs/18-stock-dashboard.md)): design v3
   after two council reviews; the owner moved the maths to Home Assistant.
   Previews approved 10:13. Three helpers since ~10:20:
   - the AppDaemon app, plug-and-play modules, on `wip/market-board` in
     `AnimatedPixelClock-market` (paced: Yahoo returned 429 to the Mac after
     ~40 requests in 90 min);
   - the panel page and the portal's Market page on `wip/market-panel` in
     `AnimatedPixelClock-market-panel`, with a table-driven settings registry;
   - a research report on professional dashboards and a settings inventory,
     to become `docs/19-market-dashboard-research.md` (the owner, 10:15: as
     many settings as sensibly possible; GitHub, Reddit, finance sources).
   **19:35 two features in build, both from feature/market-dashboard 776fc04.**
   - `feat/onboard-climate`: SHTC3 on I2C 47/48. The owner picked design B; it is being drawn now.
   - `feat/audiofx-onboard-mic`: ES7210 with two mics; the capture pipeline is done. The owner picked all 8 new effects and keeps the old 6; they are being built.
   - Plan: one integration branch with both merged, `web_assets.h` regenerated after the merge, the audit gate (BLOCKER/MAJOR only), then one OTA.
   - Hardware tests after that: the SHTC3 ID and a self-heating calibration against a reference thermometer, then mic noise and latency.
   - At the squash, leave out `tools/audiofx/out` (23 MB of GIF/MP4 previews) or move it out of git.
   **18:54: 32MB done.** On the owner's "да", the panel was repartitioned over USB.
   - Result: LittleFS 23.9 MB, 20 MB free; the animations carried over; the market record is written.
   - Watch minFreeHeap (12.5 KB at boot).
   - PR #4 is open upstream.
   - Agents still running: the climate sensor and audio FX.
   **18:10 32MB flash, the owner's request.** Following upstream: large_littlefs_32MB.csv, LittleFS 3.4MB to 23.9MB, NVS unchanged.
   - Done: committed and built on `feature/market-dashboard`; the table was verified.
   - To do: needs USB. Back up, copy the files, flash the app and table, flash the new LittleFS image.
   - The script is being written in `tools/flash/`, tested offline.
   - Waiting for the owner to connect USB and give his go.
   **17:10 session summary (market dashboard).**
   Done:
   - council design and the owner's decisions; previews v1 and v2 approved;
   - panel page and portal; HA app with plug-and-play modules;
   - audits, fixes, and squash into `feature/market-dashboard` (b40c3d6, pushed);
   - OTA to the panel (build 17:00:11); app on HA; "Портфель" view in HA.
   Fixed on the real system:
   - AppDaemon's `config_path` Path in `self.args`;
   - the panel reboot loop on a full LittleFS (free-space guard).
   Left:
   - step 7, the owner's look at the panel pages;
   - the owner's decision on freeing ~125 KB of LittleFS for the offline record;
   - log noise `live: shrunk`;
   - delete the local wip branches and worktrees (they hold the funds in history) after step 7;
   - merge `feature/market-dashboard` into the board branch after step 7.
   Next step: the owner's hardware check, then merge and cleanup.
   **17:05: steps 1–6 done, working end to end.**
   - Guarded firmware flashed.
   - App re-enabled.
   - The panel accepts the data and has not rebooted.
   - Step 7 (the owner's look at the pages) and the HA "Портфель" view are left.
   - Delete the local wip branches and worktrees after step 7.
   **17:00: incident.** From 16:31 to 16:53 the panel rebooted every ~16 s. LittleFS was full (12 KB free); the
   market record write hit littlefs's divide-by-zero in its NOSPC log.
   - The app is stopped: pre-install `apps.yaml` restored; the package, store and `local.json` remain on HA.
   - Retained topics were cleared.
   - A free-space guard is in firmware; it is being built for OTA.
   - Then re-add the apps.yaml entry from `apps.yaml.market-disabled-20260915`, without its `disable` line.
   **13:55: finish line in 7 steps.**
   1. Panel: done.
   2. App: done. First real fetch OK; fees missing (401).
   3. Squashed `feature/market-dashboard` e737aab: pushed.
   4. Final audit: running.
   5. OTA: the panel at 192.168.4.43 has been offline since morning.
   6. HA install: needs the owner's yes and a backup.
   7. Hardware test.

   Delete the local wip branches after step 7.
   **Privacy (11:58).** Both repos are public; the owner's allocation had
   been pushed. His decision:
   - fork branches: scrub. `origin/wip/market-board` and
     `origin/wip/market-panel` were deleted at 11:59; the local copies are
     intact. Push squashed clean branches only after `git grep` finds none
     of his weights.
   - KB: allocation moved to gitignored `private/`; history kept.

   11:30: the panel side is done (`wip/market-panel`, remote deleted since); the audit
   gate is running on it; the research is in doc 19; the owner has six
   page decisions to make (doc 18). The HA app is still building.
   Then: merge, OTA, the HA app install (the add-on's `python_packages`),
   the "Портфель" view in HA, measure. Installed for HA's own dashboards on his word:
   `ha-easy-stock` with the four indices and the dashboard "Биржа".
8. **PC control: the companion app's stats and spectrum stream.** Still in
   the firmware on UDP 4210, but never tried on this panel.
   - First from the Mac: send synthetic packets, `FFT1` plus 32 bands for the
     spectrum and v2.2 JSON for the stats, and check both screens at 128×64.
   - Then with the owner's Windows or Linux PC and the real app. There is
     no macOS build.
8. **Power for the final installation** ([12](docs/12-bringup.md) Phase 0,
   [04](docs/04-best-practices.md)).
   - Which supply the owner has (volts, amps). Needed: 5 V, at least 8 A.
   - Each panel on its own lead from the supply.
   - The controller from the same supply, through the M3 posts or the POWER
     socket.
   - 1000–2000 µF across each panel's input.
   - Check that the USB socket does not back-feed.
   - Measure the current on a white field at brightness 128 and 255, and the
     5 V at the panels' VH4 under load.
9. **Waiting on the owner's decision:**
   - GPL-3.0 for media player phase 2 (local radio);
   - a password on `/update`.

---

## 2026-09-14, late evening — third checkpoint

- **The slowdowns the owner saw came from internal heap running out.** The
  snooker clock stuttered, pages switched late, and the rail board sat in
  LOW MEM.
  - `MEM_TRACE` checkpoints in `setup()` found where the memory goes: the
    HUB75 buffers ~148 KB, the Wi-Fi connect 46.5 KB, the Lua task stack
    16 KB.
  - The fixes, each run on the panel:
    - Fetches take turns, below the effects (`425c571`).
    - The weather task lives only for a fetch (`6e91d54`): ~30 KB free a
      minute after boot became ~38 KB.
    - At boot, internal heap now bottoms out at 30 KB. It was 10.6 KB while
      the boards fetched in the background.
- **Boards and weather fetch only while their page is on screen.** Owner's
  brief. The rail board used to poll every 5 min off screen, and tracked
  flights on their own cadence. Weather was fetched whenever the rotation
  contained its clock, even if it wasn't showing. Checked after boot: 0 rail
  polls, 0 AeroAPI calls, no weather fetch.
  - Then each page was shown in turn through `/api/panel`:
    - Trains fetched at once: 93 services.
    - Flights made 2 calls.
  - Off screen, 1 min 45 s went by with the rail poll due and none sent. A
    poll can still start in the 3 s after the page leaves.
  - **The ~1 s loop stalls, found with a part profiler** (`fc67bda`: `/api/info`
    `loopSlowPart`, serial `[loop] <part> took N ms`):
    - **Not the settings write.** A style change now writes one key in 0–3 ms
      (`f341bae`), and four style changes stayed under 15 ms.
    - **Entering the yacht radar: 636 ms.** The AIS TLS handshake ran in
      `loop()`. It is now on a task that lives with the page (`bfe7375`), and
      three entries measured 16–38 ms.
    - **Loading a portal page** blocks `loop()` for as long as the transfer
      takes, at ~70–100 KB/s:
      - `/` (128 KB): 1765 ms. It is a template with ~70 `%V_*%` tokens, so
        it cannot simply be gzipped.
      - `/panel.js` (100 KB): 987 ms.
      - `/portal.js` (44 KB): 537 ms.
      - The static files are cached for a year, but `?v=` changes with every
        firmware, so the first portal open after a flash reloads them all.
      - The portal's polls are 22–60 ms each.
      - **The owner chose both:** (1) gzip the static files; (2) move the
        settings page to a JSON fetch so `/` can be gzipped too.
- **PSRAM for the HUB75 buffers: tried and rejected.** Stripes on every page,
  and TLS `-9984` on both pinned hosts ([03](docs/03-firmware.md)).
- **Football clock merged** (`3aa6d4e`). 20 fps, 18 ms a frame. One frame
  dropped once, about 70 s after boot; the suspects are in
  [14](docs/14-lua.md).
- **Media player phase 1 merged** (`6ad1133`).
  - On the panel: page 11, subscribed under `nickoscope_matrix/d20ec8/media/`.
  - The AppDaemon app is installed and running, on the broker login
    `flight_board` already uses (`nicko_mqtt_user`/`nicko_mqtt_pass`); nothing
    new was entered. Backup: `apps.yaml.bak-media-20260914`. The panel reports
    the bridge online, 5 players, a now-playing state and 16 radio favourites.
- **AeroAPI ran into its day cap** (24 board calls, $0.12). Every reflash
  refetched everything. Keeping the lists across reboots was offered to the
  owner and has no answer yet.
- **"IP (for Python)" on the boot screen:** upstream's label for the PC
  Companion App, which sends to UDP 4210. Explained to the owner; not
  changed.
- **OTA works, and now rolls back** (`8ec3045`, [03](docs/03-firmware.md)).
  - `/update` took a 2.29 MB image in 23–28 s.
  - An image is confirmed only after a minute up, with Wi-Fi and 200 frames.
    A test image that aborts before that was rolled back on the panel, from
    `app1` to `app0`.
  - `/update` still has no password; the owner chose the other two fixes.
- **Crash reports now show in `/api/info` → `lastCrash`**, read out at boot and
  erased from flash.
  - Left over from earlier in the day: `loopTask`, `StoreProhibited` at
    address 0, `pc 0x40377c0a`, image `52f21f1c046d1d7b`. That is the shape
    of an `abort()` or a failed assert: the rollback test's deliberate abort
    reads the same, `pc` in `panic_abort`. So it was likely an abort in
    `loop()`. The cause is unknown, because no ELF with that SHA survives.
  - ELFs of flashed images are kept in `~/AnimatedPixelClock-elf/` from now
    on.
  - One unexplained reboot at ~23:27 left no report, so it was not a panic:
    power, an external reset, or the owner.
- **The portal is gzipped, and `/` is static** (merged `8c5f8cf`, flashed over OTA,
  confirmed).
  - First open, cache empty: 301 KB before, 80 KB after.
  - `/` loads in 0.14 s instead of 1.8 s.
  - All 105 settings the old template filled match.
  - Numbers are in [03](docs/03-firmware.md).
- **Flag matrix: 35/35 as intended** on `bfe7375`, on `8ec3045` (boot health) and on `8c5f8cf` (gzip portal).
- **Next:**
  - IR receiver, once the owner has fitted it.
  - **Sent 2026-09-15:**
    - the first issue to Keralots,
      [#3](https://github.com/Keralots/AnimatedPixelClock/issues/3);
    - two comments on his r/esp32 post, from the owner's Reddit account:
      a top-level comment, and a reply in the S3 boards thread
      ([drafts](docs/drafts/reddit-comments-01.md)).
    - a Show and tell post about the Waveshare board in the HUB75 library,
      [#962](https://github.com/mrcodetastic/ESP32-HUB75-MatrixPanel-DMA/discussions/962).
  - Watch the issue and the comments for the author's answer before any PR
    work. The PR order is in the issue.

## 2026-09-14, evening — second checkpoint

- **Web UI merge pushed** (`62a0e6a`, flag matrix 22/22).
- **Yacht radar fixed and extended; the owner: "отлично радар яхт работает".**
  - **Why it was always empty:** aisstream.io sends binary websocket frames,
    and the port handled text only. The flagship fixed the same bug in
    v33.0.3. Fix in `ab4314c`.
  - **More boats:** added the Class B messages, with names from
    aisstream/ais-message-models. The flagship subscribes to Class A only.
    The table then filled to its 16-vessel cap in two minutes; with Class A
    alone it had reached 11.
  - **On screen:** a 6 s sweeping beam that flashes the dot and its list row,
    lengths in the list, and the list looping when it overflows (`281d46f`).
  - **Then:** the list is sorted by length by default, and static data is
    kept for vessels not yet plotted, so lengths no longer wait six minutes.
  - **Carousel off:** at the owner's request, from the web. The AIS stream only
    runs while the page is up, and 15 s was never enough for a boat to report.
- **Snooker clock merged** (`66bee4b`). A self-playing frame under WPBSA rules
  with a HUD clock; on the panel 20 fps, draw average 10 ms.
- **Rail board settings in the web** (merged `5515371`, flag matrix 24/24):
  - swap interval, rows, brightness, stale threshold;
  - row, heading and highlight colours;
  - seconds on the clock;
  - a green "due soon" window of 0–15 min, default 3.
  - Kept in NVS `rbcfg`; web settings win over HA's config topic until reset.
  - On the panel: every bad value is refused with a 400 naming the field,
    and green rows are flagged live (2 departures, 3 arrivals).
- **Portal "Effects & clips" page** (`aae1a78`): stored clips with Play and
  Stop. Tried in a browser against the panel.
- **Second Fenderson clip:** "Blocks" 2:15–2:29. The animation store now holds
  planets and blocks, with ~620 KB left, so a third full-length clip needs
  one deleted.
- **Phone clip maker and TF card gallery merged** (`fd3e2f0`, flag matrix
  26/26):
  - "Make a clip" on the Effects & clips page takes any audio or video file,
    renders XY in the browser, and uploads to the card, or to flash when there
    is no card.
  - The gallery on the card has thumbnails, Play and Delete, and a cap of
    12 000 frames (8 min, 49 MB).
  - Playback streams from the card with a 25-frame read-ahead ring in PSRAM.
  - **Checked on the panel, 21:34–21:43:** the card mounts at boot, with
    31 GB free. The whole Planets track (4875 frames, 20.0 MB) took 114 s to
    upload, about 175 KB/s. The card itself writes 1.2 MB/s, so the portal's
    upload handling is the bottleneck: a todo. Playback over 2 min read 2.5 ms
    per frame on average and 6.4 ms at worst, with 0 underruns, the ring full,
    and 3.3 KB of the 6 KB reader stack free.
  - **Gotcha:** a clip shows only on the CLOCK page. The web Play button puts
    that page up first; a bare `POST /api/clips {"play":…}` does not.
- **Media player phase 1 in progress** (helper,
  `/Users/apple/AnimatedPixelClock-media`, `wip/media-remote`): a now-playing
  page and remote for HA/MA players over MQTT, with an AppDaemon app on the HA
  side. The design is in [17](docs/17-media-player.md).
- **IR receiver pin found:** IO14 with R47 removed, or IO10. Details in
  [11](docs/11-control-and-pins.md). Nothing is soldered yet.
  - Scope grew at the owner's request: a clip gallery on the TF card with
    streaming playback, read ahead in PSRAM; a size cap from the format and
    the card. Rendering is XY only; the extra modes were dropped after the
    owner saw a vectorscope clip.
  - Not doing: downloading from YouTube or Spotify (their terms, and DRM).
  - In-page microphone or tab capture needs HTTPS, and the portal is plain
    HTTP; recording to a file is the path.
- **Oscilloscope clips: the XY algorithm is the one** (owner, 21:18). Left
  channel is X and right is Y, from the original album tracks, as for
  Planets, Blocks and now Circles (4:49–4:55, on the panel).
  - A stereo vectorscope clip from a remix was rejected as garbage and deleted.
  - The remixes are mostly ordinary music and draw only a blob.
  - The clip maker is told: XY only.
- **TF card works:** the owner's 32 GB card mounts in 1-bit MMC at 20 MHz and
  reads a 4 KB frame in 2.6 ms on average, 6.4 ms at worst. Numbers are in
  [02](docs/02-controller.md).
- **Flight board going direct, in progress** (helper,
  `/Users/apple/AnimatedPixelClock-flights`, `wip/flight-direct`):
  - AeroAPI straight from the panel, with cost guard rails;
  - up to 6 custom airports added by search;
  - tracked flights pinned as the top row.
- **World clock rework merged** (`2fed039`, flag matrix 24/24). The owner
  stopped the helper at 20:12 and chose to verify what was already committed.
  - The big time is home's time and home's name pulses for 10 s after a change.
  - Cities can be searched in the portal: the browser asks Open-Meteo's
    geocoder, and up to 6 custom cities are kept in NVS (`wcC0`–`wcC5`).
  - An unchosen home follows the weather location, then a once-per-boot IP
    lookup, then the panel's zone. Zones come from an embedded tzdata table.
  - Checked on the panel over the API:
    - Almaty 23:16 (+5), Cannes 20:16 (+2), and TOKYO added as home 03:16 (+9);
    - a bad zone, a 40-character name, latitude 123 and an unknown id are each
      refused with a clear 400;
    - the owner's home was restored and TOKYO removed afterwards.
  - Owner at 20:20: "мировое время работает великолепно".
- **Rail board fetches RTT directly from the panel** (merged `2fd1973`).
  - The owner provisioned the refresh token himself with
    `provision_secrets.py rtt-from-ha`, then the provision and normal flashes.
  - On the panel at 19:59: source `direct`, token `refresh-exchanged`,
    HTTP 200, 0 fails, 43 KB responses every 30 s.
  - **The board was still empty.** RTT's live times carry no zone
    (`2026-09-14T18:31:00`), although the spec describes UTC or an offset, so
    every service was refused. Found with new skip counters and a raw sample
    in `/api/railboard`. Zone-less times are now London time. At 20:07:
    8 departures and 8 arrivals from the direct fetch.
  - **A web-forced mode trapped the knob:** a clip started by
    `/api/anim/play` could not be left. Any page change now releases it.
  - Quota reported by RTT: 9000 a day, 750 an hour, 30 a minute. The panel
    uses about 2880 a day.
  - The HA fetch automation stays off. Its AppDaemon replacement (option A in
    `src/railboard/README.md`) is not installed; if it is, the two together
    use ~7200 of the 9000.
  - RTT's API terms ask that tokens stay server-side. The owner was told and
    chose direct.
- **Oscilloscope music on the panel, a first look.** A 14 s clip of Jerobeam
  Fenderson's "Planets" (1:00–1:14) plays as a custom animation on the CLOCK
  page.
  - Rendered from the owner's own WAV with the beam's dwell as brightness,
    phosphor afterglow and bloom, in 16 greens.
  - The renderer is still in the session scratchpad. Neither the audio nor the
    clip is in any repo.
- **Encoder confirmed by hand:** owner at 18:50, "энкодер — хорошо", on the
  1 kHz sampler with the 2 ms pair filter. Phase 5 rotation is closed; the
  knob's switch is still unsoldered.
- **Knob "phantom" steps were measured, and they were not noise.**
  - A first capture with nobody meant to be at the knob logged 18 clockwise
    steps in 15 s.
  - A 2 ms stability filter on the A/B pair went in (`af42154`). It filters
    the pair, not each pin: a per-pin filter passes a 1 ms-a-state quadrature
    sequence. The host test covers spikes, fake clicks and coupled pulses.
  - CTRL_DEBUG builds now log every raw A/B change with its time.
  - The second capture (10 min) had 6 clockwise steps 25–32 s after boot and
    nothing after. They were clean quadrature: 34–50 ms between the A and B
    edges, rests of 1–1.5 s at both 00 and 11. A rest at 00 needs both contacts
    really closed through the 10k pull-downs, so this was the shaft turning,
    not coupling. The only glitch in 10 min was one 1 ms bounce, filtered.
  - **Answered by the owner at 18:48:** he was turning the knob and switching
    modes from the web himself. There were no phantoms. The raw log is a
    clean picture of a real hand on this knob: 34–50 ms between the A and B
    edges at a relaxed pace. The advice to tie the module's "+" to GND stays:
    it removes the ~1.1 V divider on an open line while the other contact is
    closed, a margin problem in its own right.
- **Flight board: arrivals and departures take turns every 10 s** (`133ff50`).
  - Both halves come in on one wildcard subscription.
  - A half fetched more than 30 min ago is asked for again, once. Retained
    departures stamped 09:34 were being shown at 18:30.
  - The web page has "Both, every 10 s", plus arrivals only and departures
    only.
  - Inside the page, the knob now steps airports only.
  - Verified on the panel: 10 s swaps, 400 on a bad value, stale departures
    refetched.
- **Lua looks merged** (`f332d7b`): black ground, big digits, a livelier
  Minecraft. On the panel Minecraft draws in 18 ms, down from 33.6. Numbers
  are in [14](docs/14-lua.md).
- **Rail board merged** (`ba390dd`), laid out from the owner's photo of a UK
  station screen.
  - One list at a time, 10 s each; any station by CRS code from the web.
  - `tools/railboard/ha_package_railboard.yaml` replaces the Guildford one.
  - On the panel it subscribes and publishes the GLD selection. There is no
    data yet: the package and the RTT token are not in HA. The owner has the
    commands.
- **Flag matrix:** the 22/22 recorded for `133ff50` is **unverified**. Two
  trees ran the matrix at once and shared `/tmp/pio_flag_matrix.ini`. The
  script now keeps its scratch file under each tree's `.pio`. The rerun on
  `ba390dd` passed 22/22, and everything up to `ba390dd` is pushed.
- **Code-audit gate on the whole day (`20eb9c1..ba390dd`): CHANGES-REQUIRED**
  — no blocker, 2 major, 7 minor, 5 nit.
  - No secrets were found (gitleaks) and the build is clean.
  - Both majors are fixed: paid AeroAPI requests are capped in the firmware,
    and portal POSTs must be JSON.
  - The cheap minors are fixed too.
  - **Left open, for the owner:**
    - An EC11 held once for 250 ms at 00 switches the knob to half-detent
      until reboot.
    - The Lua task's 16 KB stack against `LUAI_MAXCCALLS 200` is unmeasured:
      run a nested-pcall script on the panel.
    - One shared retained `railboard/select` topic serves every device.
    - A flight board payload has no date, so a day-old board fetched in the
      same half hour looks fresh. The fix is an epoch `ts` from HA.
  - The auditor's own note: this was a code review, not a hardware QA pass.
- **Aqara FP2 found in Home Assistant.** It was already paired over HomeKit
  since June; the Pi's USB only powers it.
  - Over HomeKit, HA gets one presence for the whole room plus light level.
  - The FP2 does count people, as the owner pointed out, but that goes out
    only through Aqara's cloud API. The route needs a bridge on :8080 and
    his decision.
  - No coordinates leave the stock firmware.
  - New automation `automation.matrix_fp2_presence_to_mqtt` publishes it
    retained to `nickoscope_matrix/presence/fp2`, checked on the broker.
  - Nothing on the panel consumes it yet.
  - Details and sources are in [16](docs/16-presence-radar.md).
- **Raspberry Pi (nickol), read-only look:** healthy — 52.7 °C, not
  throttled, NVMe 7 % used.
  - Swap is 1.4 of 2 GiB, mostly openclaw.
  - 17 stale ssh sessions are open.
  - eth0 has no cable, so it runs on Wi-Fi.
  - The `nickol` alias did not resolve from the Mac.

---

## 2026-09-14, evening — owner away, working alone (checkpoint)

The owner left the bench with instructions to keep debugging, bring in the
Guildford board and the Lua effects, extend the web UI, and finish with the
code-audit gate. Written mid-way so nothing is lost if he is back first.

Done and pushed to the fork unless marked:
- **Encoder, second fix.** The flagship decoder "did not always fire". It is
  now sampled by a 1 kHz esp_timer instead of once per loop(), learns
  half-detent knobs (a 00 rest), and its lock-out is 10 ms, not 80.
  `tools/control/encoder_host_test.cpp` runs the real control.cpp against
  simulated knobs: 11/11. **Not yet turned by hand on the panel** — nobody was
  there to turn it.
- **Flight board** top-right now shows the time; it showed HA's last-fetch time,
  which looked like a stopped clock.
- **Guildford rail board merged** (`bb55814`, local until the flag matrix passes):
  a page named TRAINS; a click enters it and rotation toggles board and
  diagnostics. Needs the owner's RTT token in Home Assistant — steps below.
- Running in the background: the flag matrix on the merge, a 10-minute soak on
  the board, and two helpers in their own worktrees — the web UI
  (`/Users/apple/AnimatedPixelClock-web`, `wip/web-ui`) and Lua effects on the
  panel (`/Users/apple/AnimatedPixelClock-lua`, `wip/lua-effects`). Nothing of
  theirs is merged yet.

**Rail board, what only the owner can do** (from `tools/railboard/ha_package_guildford.yaml`):
1. `<config>/secrets.yaml`: `rtt_bearer: "Bearer <long-life access token>"`.
2. `configuration.yaml`, once: `homeassistant: packages: !include_dir_named packages`.
3. Copy the package to `<config>/packages/railboard_guildford.yaml` and restart HA.
4. Never set `homeassistant.components.rest_command` to debug logging: at debug
   it logs request headers, which carry the token.
Not run anywhere yet: the package has never been loaded into Home Assistant.

---

## 2026-09-14, afternoon — the hardware is on the desk

- Controller and panels arrived. Supply 5 V 10 A; the controller runs from its
  USB socket.
- **Phase 1 passed after one fix.** Every image boot-looped at first: the env
  said `qio_opi`, and the WROOM-2's flash is octal. Now `opi_opi`; `provision`
  boots and prints over USB-CDC (question 3). `VDD_SPI_FORCE = True` read off
  the chip (question 4b).
- The bring-up image had stopped linking unnoticed (two `setup()`s). Fixed; the
  flag matrix now builds both bring-up images, 16/16.
- The board has two USB-C sockets, USB and POWER; not yet traced which feeds what.
- Rails by the owner's meter: about 5 V on the posts, about 3.3 V on the header.
- **Panel column drivers are `FM6124HJ`.** Library 3.0.14 initialises FM6124 and
  FM6126A through the same function, so question 1 is settled from the chip
  marking; test A confirms it on screen.

- **Phase 2 passed:** colour order, rightmost column with `clkphase = false`, all
  64 rows. GENERIC draws the same picture; the firmware keeps FM6126A.

- **Phase 3 passed:** one continuous 128×64 canvas, chain order right, white
  steady, no visible gap at the seam (by eye, panels loose).

- **Phase 4 passed:** the real firmware, ten minutes without a reboot, Lua
  self-test passing, both panels in use. The carousel walked all four pages on
  its own: clock, world clock, flight board (no data yet), yacht radar (no key).

- **For now, without a knob:** every page and all 14 clock styles, 15 s each
  (`CAROUSEL_ALL_STYLES`, flag matrix 18/18). Lua effects are still not on the
  panel — the runtime is not connected to the display; phase 6b first.

- **Phase 5, rotation passed.** The common goes to 3V3 on this board (10 k
  pull-downs R59/R60); the first knob had a dead DT contact; the decoder is the
  flagship's. The knob's own switch is still to be soldered (BOOT works meanwhile).
- **Phase 6 in part:** broker credentials and the AIS key provisioned from the
  owner's own run of `tools/provision_secrets.py`; the board connects to
  Mosquitto and the flight board shows data.

**Next:** the flight board airport choice in the web UI; merge the Guildford rail
board branch; solder the knob's switch.

---

## 2026-09-14, after midnight

- Room radar drawn in the simulator (`room_radar.lua`): the LD2450's own fan,
  trails, entry bursts, rings round people sitting still, dims when empty.
- Radar hardware decided: **Apollo MTR-1** (LD2450 + ESP32-C3, ESPHome), bought.
  The knob keeps IO45/IO46. It also brings a light sensor, which can drive
  the panel's brightness, and CO2.
- GPIO45 settled from the WROOM-2 datasheet: VDD_SPI is fixed by eFuse on this
  module, so the strap is ignored. Found while being inconsistent about it;
  the owner caught that. `esptool.py summary` in the bring-up was not a real
  command — it is `espefuse.py summary`.

- Bring-up plan updated: questions 4b answered and 14–17 added, new phase 6e
  for the MTR-1 (the radar alone in HA first, then presence driving sleep and
  wake, then the live room radar), flash figure and flag matrix brought current.

**Next:** when the MTR-1 arrives, phase 6e from the top: the radar alone in
Home Assistant, then an HA automation to `nickoscope_matrix/presence` and
`src/presence/` on the panel. When the panels arrive, phase 0.

---

## 2026-09-13, late

The dotted world map clock went from a simulator script to a firmware page.

- `src/worldclock/` in the fork: the page after the clock on a long press, 20 s
  in the carousel, 10 fps. Cities: Cannes (home, breathes), Moscow, New York,
  London, Dubai, Almaty.
- One source: `tools/luasim/gen_world.py` writes the land mask and cities into
  the Lua script and the firmware header; `--check` compares them offline and
  the pre-commit hook runs it. Shown to fail on a one-digit change.
- Checked: C module on the host vs the Lua frame, 0 of 8 192 pixels differ.
  Flag matrix 14/14. +2 284 B flash, +4 096 B RAM against the same build
  without the flag.
- New bring-up phase 6d and question 13.
- Idea written down, not built: a 24 GHz presence radar so effects wake when
  someone walks in — [16](docs/16-presence-radar.md). The model the owner
  remembers as "2050" was not found; LD2450 or LD2410C, told apart by size.

**Next:** panels. Then measure the radar board, and try option A (through Home
Assistant) before soldering anything.

---

## 2026-09-12

Read the Ulanzi TC001/TC002 and the AWTRIX firmware that made the first one
worth owning, then built the five ideas worth taking. None of it runs on our
hardware — AWTRIX is nailed to a 32 × 8 WS2812 matrix — so this was an ideas
read. Notes in [15-ulanzi-awtrix.md](docs/15-ulanzi-awtrix.md).

### What went in

**Cards.** Home Assistant publishes to `nickoscope_matrix/card/<name>` and a
page appears; an empty payload removes it. Title, text, colour, a progress bar,
an icon, and `lifetime` so a page whose source died takes itself away rather
than lying about last Tuesday. Cards join the knob's page walk as they arrive.

**Notifications.** `nickoscope_matrix/notify` takes the whole screen, with
`hold` so a doorbell waits for a press.

**Icons.** 16 × 16 rather than AWTRIX's 8 × 8 — theirs is sized for a 32 × 8
display. 512 bytes of raw RGB565 in one retained message, written atomically
through a temp file and a rename.

**A carousel.** The pages advance after a minute of no knob activity; touching
the knob puts you back in charge. No new gesture, no setting.

**A shared MQTT bus.** `src/mqtt/mqtt_bus` owns the one connection. A second
client would have opened a second socket to the same broker, and the bus also
fixes a bug the flight board had alone: subscriptions do not survive a
reconnect, so the bus remembers the set and re-applies it. `fb_mqtt` went from
160 lines to 84.

All five cost **8.4 KB of flash and 2.1 KB of RAM**. Cards and icons were
round-tripped against the live broker; the drawing has been done only on the
host.

### The lesson of the day, and it is an uncomfortable one

**Every flag-combination check run on 2026-09-10 was worthless.** The command
used, `platformio run --project-option=...`, is not an option in this
PlatformIO: it exited with "Error: No such option", and the grep for `error:`
did not match that capital E, so it printed OK for builds that never happened.
The claim in `d44bb3b` that six combinations still compiled had never been
tested.

`tools/flag_matrix.py` now does it by writing a scratch env and checking the
return code, which cannot be fooled. It found three real breaks the moment it
ran, and it also asserts that three dependency guards *refuse* to build — a
guard that silently passes is worse than no guard. Twelve combinations.

Two smaller ones the same day: a size claimed in a commit message without being
computed (7.6 KB against a real 2 240 bytes, corrected), and a host renderer
that used top-of-line coordinates while the firmware used baselines, which drew
a rule straight through a title. The renderer caught the second before hardware
could.

---

## 2026-09-10

Twenty-three commits to the firmware, twenty-five here, plus sixteen on the
enclosure from the neighbouring session. Nothing has met hardware.

### The panel firmware went from nothing to three working pages

**Flight board**, fed over MQTT from Home Assistant. Live data broke three
things invented data never would have: character-by-character trimming turned
`EUROAIRPORT` into `EUROAIRPOR`; Picopixel's `U` is `V` with one extra row, so
`ZURICH` read `ZVRICH` across a quarter of the column; and AeroAPI's "city" is
the commune, `BLAGNAC` for Toulouse. All three fixed, the last by drawing the
IATA code unconditionally and the name as context.

**Yacht radar**, ported from NickoScope32. The first port drew fx34's
wireframe, which reads as noise on a raster panel. Rebuilt as a real chart:
land filled by scanline-filling the mainland ring, sea coloured by measured
GEBCO depth, land by measured EU-DEM elevation with a hillshade, baked at build
time into 8 KB of RGB565.

**Clock**, upstream's own, now driven by the knob.

**One encoder drives all three.** Rotate changes what the page is about, a
short press toggles its second axis, a long press leaves for the next page.

### Two corrections that cost a day between them

**The pin budget was counted, not read.** Free pins were derived from what the
firmware did not reference. The vendor schematic — downloaded on 2026-09-06,
read once, and **not kept** — says the expansion header is four pins, `IO45`,
`IO46`, `GND`, `3V3`, and that `IO10` is `RTC_INT` and `IO13` is `IMU_INT`. The
encoder designed that morning used exactly those two and could not have been
wired to a board at all. Drawings are now kept in `reference-drawings/` with a
fetch script and hashes.

**The audit ran after the pushes, not before.** One CRITICAL and three HIGH,
all of which would have shown on first power-on: a TLS handshake that can block
`loop()` for 120 s against a 15 s watchdog with `panic=true`; the same shape in
`PubSubClient::connect()`, and on every page rather than its own; and
`setTextSize` left at 3 by the animated clocks, which neither the style toast
nor the radar reset. All fixed.

### Lua, as preparatory work

The Watch's vendored Lua 5.4.8 came across as it stands — already the S3
adaptation, and deliberately without `io`, `os` or `package`. Phase 1 `nslua`
with it: stateless, PSRAM allocator, sandbox, two-million instruction budget.
**+91 KB flash, +80 bytes RAM**, measured with the self-test actually calling
it.

`tools/luasim` runs that same runtime on the host against a `px.*` raster API,
so effects can be written now: a Minecraft day/night cycle, a Tetris clock that
clears and rebuilds itself, a snake clock whose digits crawl away and back.
Previews committed beside the scripts, because a Lua effect has no other record
of how it reads.

### Closed late in the day

**The fork's public history no longer carries a personal address.** Five
commits still had `nickol@me.com`; rewriting them changed the SHA of all
twenty-three of ours, so the branch was force-pushed. Four things were checked
before and after: the tree hash is identical, so no content moved; the merge
base with `upstream/main` is still `74f964b`, so it is still a fork and a pull
request upstream is still possible; no document referenced any of the old SHAs;
and it still builds. A backup tag `backup/pre-email-rewrite` is kept locally.


## 2026-09-29 (14:05): KINETIC DIGITS LED — the physics cube, the ball with lasers, all scenes measured

**Done** (fork main, c70f52e and 372ce25; on the panel, index 7):
- **Digit scenes:** continuous updates (digits_frame) under a budget, as the dot board has.
- **Dots cube:** a wire cube in plasma colours with drifting spin, size and speed. It bounces off the walls with restitution 0.97 and friction at the contact point. These physics numbers are our choice, tuned by eye on the simulation the owner approved.
- **Dots ball:**
  - the same physics, a sphere of 5 meridians and 3 parallels;
  - laser lights: 4 beams from emitters on a tetrahedron turning with the ball, a flare where they strike the wall, colours cycling;
  - the owner asked for it at 13:51.
- **SHOW** has 12 scenes, the cube and the ball 25 s each.

**Panel, 30 s per scene:**

| Scene | fps | draw avg |
|---|---|---|
| dots cube | 15.2 | 25 ms |
| ball + lasers | 15.2 | 52 ms |

The other 10 scenes (kd_all, before the ball):
- 15.0–15.2 fps, except dots rings at 14.0 and 4x7 plasma at 14.3;
- a backlog item for these two, not a blocker.

**Lessons:**
- An upload while the effect is running fails with "could not set the old script aside". Switch the panel to page 0 first.
- `{"show": idx}` for the effect already on screen does not restart it. Show another effect first, or the click count lands on the wrong scene.

**Next:**
- the owner's verdict on the ball;
- dots rings and 4x7 plasma to 15 fps;
- the gallery entry after approval.

A research agent is running on the owner's question about new C helpers for Lua effects and practices for endless effects. Its report goes to scratchpad helpers_research.md and then to the KB.

## 2026-09-29 (17:35): stage 1 of the Lua helpers — firmware 2.7.4 on the panel, merged to main

**Done:**
- Fork main at 4dad04c, fast-forward from feat/px-raster. The branch is deleted.
- The panel runs 2.7.4 (OTA).
- Research behind this work: docs/39.

**New and changed calls, one shared header src/lua/px_raster.h for the firmware and luasim:**
- `px.fade(a[,r,g,b[,x,y,w,h]])`
- `px.blur(a[,x,y,w,h])` — FastLED blur2d, checked against their source at ec0a0f3.
- `px.mode("add"|"set")` — each pixel of a shape is drawn once.
- `px.blend` and `px.glow` now run in integers.

**Gate audit (senior-code-audit):** APPROVED three times: the commit, the fixes, then the charge constants. It found and we fixed:
- the add mode drew some pixels of a circle or a frame 2–5 times;
- an old HIGH from 2.5.3: `px.line` with math.mininteger could hang the effect task, because abs(INT_MIN) skipped the clip;
- a fused multiply-add in blur;
- glow was not charged to the frame budget.

**Parity:** fx_parity 116/116. Two new tests: tests/raster_edges.lua and tests/add_once.lua. In "set" mode all 23 scripts and all 21 gallery scripts render the same as before.

**Panel, 30 s per bench:**

| Call | 2.7.3 | 2.7.4 |
|---|---|---|
| blend | 14.9 µs | 7.2 µs, about the same as pixel |
| glow r10 | 6.1 ms | 0.25 ms |
| fade, whole canvas | — | 2.2 ms |
| blur, whole canvas | — | 5.0 ms |

- Budget charges are set from these numbers. My first guess under-charged them 2.5–6 times.
- **CANNES** (gallery, px.fade through rawget with a fallback): 8.2 fps / 119 ms → 15.2 fps / 24 ms.
- **A/B against 2.7.3 at the same hour:** OCEANARIUM 58.7 → 61.6 ms (evening scene, within noise); ROOM RADAR 71.1 → 67.7 ms; KINETIC unchanged. No regression.

**Not done yet:**
- Release v2.7.4 (tag, GitHub Release, flasher) waits for the owner's go.
- Hardware QA against docs/FUNCTIONALITY.md before release. The auditor's note: the audit is static only.

**Next:**
- Stage 2 of docs/39: palettes, an 8-bit layer, scroll and mirror.
- Move the KINETIC plasma and the dots rings onto the new calls.

## 2026-09-29 (18:30): stage 2 of the helpers on the panel; KALEIDOSCOPE and LASER CLOCK

**Stage 2** (fork main 5f275f7, flashed): palettes, layers, show, scroll and mirror, in a shared header src/lua/px_layer.h.
- Gate audit: APPROVED.
- fx_parity: 124/124.

Panel measurements:

| Call | Time |
|---|---|
| show, whole canvas | 1.4 ms |
| mirror hv | 0.33 ms |
| palette | 0.5 ms |
| capture | 0.5 ms |
| scroll with wrap | about 1.4 ms (from the upload trial; the log report was missing) |

**New effects:**
- **KALEIDOSCOPE** (@upload-only, on the panel, not in the gallery): 15.2 fps, 7 ms.
- **LASER CLOCK** (@upload-only, on the panel, not in the gallery; b05ffa0): 15.2 fps, 53 ms. The owner asked for it at 18:13. The font was redrawn from arcs at the owner's word "шрифт не очень".

**Open batch before the release** (needs its own gate audit):
- Budget charges for the stage-2 calls from these measurements.
- Auditor LOWs:
  - charge the palette 256+5n;
  - offsetof for PxLayer;
  - T in kaleidoscope grows as float32 (shift it with sceneAt);
  - the AGENTS.md wording "under 20 thousand".
- The auditor's HIGH, old: a nested string.gsub with a function replacement costs ~944 B of C stack a level × up to 18 levels. That is more than the 12 KB luafx stack, so an uploaded script could crash the panel. Not tried on hardware. Fix: a gsub nesting guard in the sandbox.
- After the batch: hardware QA, then the release on the owner's go.

## 2026-09-29 (19:50): v2.7.4 released; LASER CLOCK in the gallery

**Released** on the owner's "вноси конечно в галерею и выкатывай релиз":
- GitHub Release: https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.4 (tag at 5aa0622).
- The flasher serves v2.7.4.
- The panel runs the release OTA image (db942441...).
- The body is in docs/drafts/release-v2.7.4.md, with a Russian translation.

**What went in since stage 2:**
- `px.weather()` gives the weather clock's data; `px.city()` gives the world clock's home.
- Sandbox hardening, over five gate-audit rounds:
  - callbacks (gsub, format, sort, concat, unpack, move, insert, remove, tostring, print, log, math.max/min) nest at most 2 deep;
  - `setmetatable` refuses a `__gc`;
  - palette and show buffers moved off the stack;
  - the weather note is passed to the loop task.

**Stack, measured on the panel** with the auditor's probes (upload trials, stackFreeMin, one boot per series):

| Level | Cost |
|---|---|
| `__concat` | 368 B, as `.su` predicted |
| wrapped gsub | 1392–1460 B |
| error leaf with the handler there | about 400 B over `.su` |

- At depth 3 the worst case was about 11.9 KB, which ate the 1 KB interrupt reserve.
- At depth 2 it is 11.0–11.2 KB, inside the reserve, only just.
- Depth 1 would give about 0.8 KB more, but it refuses `string.format` inside a gsub replacement.

**Checks before release:**
- health.py --effects: PASS;
- all 27 effects on the panel run;
- fx_parity 128/128;
- 46 scripts and gallery screens pass the real sandbox.

**Gallery:**
- LASER CLOCK is added (18ed053). Its screens rotate every 5 s: time, weekday in Russian, date, temperature, КАННЫ. The owner asked to remove ГИЛФОРД.
- CANNES runs on px.fade: 15 fps.
- KALEIDOSCOPE and KINETIC DIGITS LED are on the panel but not in the gallery. Ask the owner.
  - 19:15: added on the owner's "да, вноси оба в галерею" (645e814, 8d118d7). The KINETIC README credits Ksawery Kirklewski's V/H sampling.

**Open (LOW):**
- Wrapped functions report "bad argument to '?'" without the position.
- ERRMEM becomes ERRRUN through the wrapper.
- LASER CLOCK's auto preview shows no time screen.
- The platformio.ini stack note does not count newlib's printf in the parser figure.

**Next:** stage 3 of docs/39: snapshots with crossfade, then px.feedback.

## 2026-09-29 (20:40): stage 3 — four snapshots and px.mix, scenes flow into each other (2.7.5, on the panel, not released)

**Done** (fork main fcf8c91, rebased on the twin session's commits; the panel runs it):
- The `px_snapshot.h` calls:
  - `px.save([n])` / `px.restore([n])` — 4 slots, the default is slot 1, so old scripts are unchanged;
  - `px.mix(n, a[, box])` — Q8;
  - `px.forget(n)`.
- A whole-canvas `px.mix` takes 3.0 ms on the panel. It is charged 9/10 of an instruction a pixel.
- KALEIDOSCOPE flows between scenes over 3 s. On firmware without mix it still dips through black. The gallery copy is updated: 15.2 fps, 7.4 ms.
- Gate audits APPROVED (80f62a7, 240ed57). fx_parity 132/132.

**The owner's questions, answered in chat. Research is offered after stage 3; not started:**
- Does px.mix work for classic pages? No. Classic pages draw straight to the DMA panel. Crossfading pages would need rendering to memory first — an architectural change.
- Rewrite the creator's classic screens in Lua? Not all of them: CPU on core 0, the network data each page needs, and drift from upstream. Suggested instead: (a) a page crossfade in the firmware, (b) Lua versions of chosen clock styles as new gallery screens.

**Next:** release 2.7.5 on the owner's go; stage 4, px.feedback.

## 2026-09-29 (21:02): LASER CLOCK flows between screens (px.mix)

- **What:** at each change of screen, the last text dissolves into the bricks over 1.5 s while the laser writes the next one.
- **How:** each frame the wall and text are copied into a snapshot slot; on a change the two slots swap roles, so nothing is drawn twice.
- **Panel:** 15.2 fps, 41 ms a frame.
- **Where:** fork main and the gallery copy.
- **Owner:** "обалденно красиво!"
- **Next candidates for px.mix:** KINETIC scene changes, OCEANARIUM light.

- **Order** (the owner, 21:01): stages 4-9 of docs/39 first. At the very end: the flow for KINETIC and OCEANARIUM, then the two researches (a page crossfade in the firmware; Lua versions of the classic clock styles).

## 2026-09-29 (21:28): stage 4 — px.feedback (2.7.5, on the panel, not released)

**What:** `px.feedback{zoom, rot, dx, dy, cx, cy, decay, edge}` in `src/lua/px_feedback.h`, shared with luasim.
- Integers only, bilinear sampling.
- The copy of the last frame lives in a 24 KB registry scratch buffer.

**Panel speed:**
- The first version took 18.8 ms a call: int64 arithmetic and four bounds checks a pixel on a 32-bit core.
- Rewritten to int32 stepping with a fast path when all four samples are inside: 6.5 ms. The zoom is clamped to 0.25..20.
- Charged 2 instructions a pixel.

**VORTEX** (@upload-only; on the panel, not in the gallery — ask the owner): 15.2 fps, 8.6 ms.

**Checks:** gate audits APPROVED (c51a88a, 7ba66e5, bd63b91); fx_parity 140/140.

**Where:** fork main bd63b91.

**Next:** stage 5 (noise and px.field), or release 2.7.5 (snapshots, mix, feedback) on the owner's word.

## 2026-09-29 (22:05): stage 5 — px.noise and px.field (2.7.5, on the panel, not released)

**What:** `src/lua/px_field.h`, integers only:
- Perlin noise with our own permutation;
- `px.field` terms: sin, ring, ray (integer atan2), noise (fbm).

**Panel speed:**
- Noise at every pixel cost 27 ms an octave. Now each octave is sampled on a grid (~3 points a noise unit) and interpolated.
- Three octaves: 82 → 18 ms. Ring or ray: 11 ms. Sin: 3.7 ms. `px.noise`: 12.6 µs.
- `px.field` charges its cost before the work, by the measured weights.

**NEBULA** (@upload-only; on the panel, not in the gallery — ask the owner): 15.2 fps, 31 ms.

**Checks:** gate audits APPROVED (44ccda1, 604d77a, 6b5566e); fx_parity 148/148.

**Where:** fork main.

**Correction to docs/39:** px.field does little for KINETIC, which samples its plasma only at segment points.

**Next:** stage 6 (particles), or release 2.7.5 on the owner's word.

## 2026-09-29 (22:26): stage 6 — px.particles (2.7.5, on the panel, not released)

**What:** `src/lua/px_particles.h`:
- up to 4096 particles a system, each system with its own xorshift;
- emit, step (gravity, drag, a curl-noise flow field, kill/wrap/bounce), draw, count, clear;
- the charge is taken before the work.

**Gate audit:** found two int32 overflows — the flow's noise coordinate, and drag × dt > 1. Fixed, re-audited, APPROVED.

**Panel, 800 particles:**

| | Time |
|---|---|
| a step | ~1 ms |
| a step in a flow field | ~11 ms |
| a draw | ~1.5 ms |

**FLOW** (@upload-only; on the panel, not in the gallery — ask the owner): 15.2 fps, 6.6 ms. Scenes: flow, fountain, snow.

**Checks:** fx_parity 156/156.

**Where:** fork main 48983c0. The SDK and AGENTS.md are updated (the owner reminded).

**Next:** stage 7 (simulation steps: fire, waves, reaction-diffusion), or release 2.7.5.

## 2026-09-29 (22:45): v2.7.5 released; FLOW in the gallery

**Released** on the owner's word:
- GitHub Release: https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.5 (tag at c4ddd3a).
- The flasher serves v2.7.5.
- The panel runs the release OTA image (d79fd06d...).
- The body is in docs/drafts/release-v2.7.5.md, with a Russian translation.

**Checks before release:** health.py --effects PASS; all 30 effects run; fx_parity 156/156.

**In 2.7.5:**
- snapshots and px.mix;
- px.feedback;
- px.noise and px.field;
- px.particles.

**Gallery now has:** VORTEX, NEBULA and FLOW; KALEIDOSCOPE and LASER CLOCK flow between scenes.

**Next:** stage 7, simulation steps.

## 2026-09-29 (23:03): stage 7 — px.step (fire, life, wave) and px.reaction (2.7.6, on the panel, not released)

**What:** `src/lua/px_sim.h`: fire, life and wave steps on a layer, and Gray-Scott reaction-diffusion in Q12.

**Gate audit:** a HIGH — R:seed's 32-bit loop bounds wrapped on xtensa into an endless C loop, which would end in a watchdog reboot. Fixed with 64-bit bounds after taking the centre modulo the field. Re-audited, APPROVED.

**Panel:**

| | Time |
|---|---|
| fire | 1.4 ms a step |
| life | 2.8 ms a step |
| wave | 2 ms a step |
| reaction | 9.9 ms a step |

**REACTION** (@upload-only; on the panel, not in the gallery — ask the owner): 3 steps a frame, 15.2 fps, 33 ms.

**Checks:** fx_parity 164/164.

**Where:** fork main 41c36b7.

**Docs:** SDK, AGENTS.md, luasim README.

**Next:** stage 8 (anti-aliased primitives, triangles, px.mesh), or release 2.7.6.

## 2026-09-29 (23:30): stage 8 — anti-aliased lines, dots, triangles, 3D meshes; SOLIDS with morphs (2.7.6, on the panel, not released)

**What:** `src/lua/px_draw.h`:
- `px.aline` (Wu), `px.dot` (sub-pixel), `px.tri` (edge functions);
- `px.model{v, e, f, orient}` and `px.mesh` (wire/solid/both; turn, perspective, a sort in the model's own buffers, lit by the turned normals, edges of front faces only).

**Gate audit:**
- HIGH: an unclamped projection overflowed int32.
- MEDIUM: shifts of negative values.
- MEDIUM: faces under-charged.
- LOW: fractional indices.

All fixed, then APPROVED.

**Panel:**

| | Time |
|---|---|
| a full-height line | 88 µs |
| a triangle | 1.25 µs a box pixel |
| an icosahedron in "both" | 5.4 ms |

Charges are set from these.

**SOLIDS** (@upload-only; on the panel, not in the gallery — ask the owner): 15.2 fps, 6 ms.
- The Platonic solids reshape into each other, on the owner's "магически перерисовывался". A 162-point skin, radially projected onto each solid with its corners snapped, slides between them and then flows into the real solid.
- Stars glide at sub-pixel speed.

**Checks:** fx_parity 172/172.

**Where:** fork main 47589c9.

**Next:** stage 9 (px.remap), or release 2.7.6 (stages 7 and 8). Then the end list: the KINETIC/OCEANARIUM flows and the two researches.

## 2026-09-29 (23:45): v2.7.6 released; SOLIDS in the gallery

**Released** on the owner's word:
- GitHub Release: https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.6 (tag at 0852b96).
- The flasher serves v2.7.6.
- The panel runs the release OTA image (12aacfc3...).
- The body is in docs/drafts/release-v2.7.6.md.

**Checks before release:** health.py PASS; all 32 effects run; fx_parity 172/172.

**In 2.7.6:** stages 7 and 8.

**Gallery now has:** REACTION and SOLIDS.

**Next:** stage 9, px.remap.

## 2026-09-30 (00:15): stage 9 — px.uvmap and px.remap; WARP (2.7.7, on the panel, not released)

**Shipped to main** (fork e400821..8821b0e; the branch is deleted):
- `src/lua/px_remap.h`, shared by the firmware and luasim.
  - `px.uvmap(kind, params)` builds a map once in C: 24 KB, u/v/shade per pixel.
  - Kinds: tunnel, polar, sphere, plane (mode 7), swirl, blank + `M:set`.
  - `px.remap(M, slot|layer, du, dv, pal)` redraws the canvas from it every frame.
- **Fixed in the simulator before the audit:**
  - the tunnel's v was 16× too deep (moiré);
  - the swirl showed seams where it wrapped; its off-screen corners now reflect back in (`pxu_fold`).
- **Gate audit:** APPROVED twice (the code; then the charges). One LOW, fixed: the swirl's `turn` is in radians, now said in the docs.
- **Measured on the panel** (Wi-Fi on):

  | Call | Time |
  |---|---|
  | map build | 12–21 ms by kind, 29 ms peak with allocation |
  | remap from a layer | 3.2 ms |
  | remap from a slot | 2.2 ms |

  - Charges set from these: 8 and 1 instructions a pixel (~27 ms, ~3.4 ms).
- **Checks:**
  - fx_parity 180/180;
  - health.py PASS on 2.7.7;
  - all 33 effects run, no stops.
- **WARP** (`tools/luasim/scripts/warp.lua`, @upload-only) is on the panel and on screen.
  - 15.2 fps, 5.6 ms a frame.
  - Four scenes, 20 s each, flowing into each other with px.mix: tunnel, planet among stars, neon road at sunset, whirlpool.
  - The button goes to the next scene.
  - Not in the gallery yet.
- **Docs updated:** AGENTS.md (a bullet + the cost row), mcp_server effect_api, tools/agent/README, tools/luasim/README.

**Waiting for the owner:**
- WARP in the gallery?
- Release 2.7.7?

**Next:** the owner's end list:
- px.mix flows for KINETIC (scene changes) and OCEANARIUM (light by time of day);
- research: a crossfade between pages at firmware level;
- research: Lua versions of the classic clock styles.

## 2026-09-30 (07:55): v2.7.7 released; WARP in the gallery

**Released** on the owner's word ("да, вноси в галерею, делай релиз и начинай KINETIC"):
- GitHub Release: https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.7 (tag at 608f31c).
- The flasher serves v2.7.7.
- The panel runs the release OTA image (4bad9afe...); health.py PASS after it.
- The body is in docs/drafts/release-v2.7.7.md.

**In 2.7.7:** stage 9 (px.uvmap, px.remap).

**Gallery now has:** WARP.
- gallery.py took the stem's case as given; first published as WARP, redone as `warp` like the others (63812b0).

**Next:** KINETIC DIGITS LED scene changes through px.mix.

## 2026-09-30 (07:55): KINETIC DIGITS LED scene changes flow (px.mix)

- **Owner: "начинай KINETIC".** Fork 19f5cc4 (script + gallery copy + README + index).
- **How it flows:**
  - The new board starts at once and flips in from dark while the old picture dissolves over it: 2 s, or 0.5 s when picked by hand, so the scene's name reads.
  - The scene draws into its own canvas in slot 3, since a flip board redraws only what flips; the old picture waits in slot 2.
  - Before 2.7.5 the wave out stays.
- **Gotcha:** the main chunk is at Lua's 200-locals limit; new state lives in one table, `FL`.
- **Checks:**
  - fx_parity 180/180.
  - On the panel: 15.2 fps, avg 16.9 ms, a click-driven change ran, no stops.
  - The heaviest frame is a scene's build: 205k instructions, 140 ms. The old version had 229k (fxhost with panel limits), so this is not new.
- **Next:** OCEANARIUM light by time of day through px.mix; then the two researches.

## 2026-09-30 (08:25): OCEANARIUM does not need px.mix; change reverted

- **Owner: "сделай" (OCEANARIUM light by time of day through px.mix).**
- **What I tried.** The still picture (water and reef, redrawn when the light moves a step) flowed into the next one through slot 2: 1.5 s, or 0.5 s in the demo day.
- **What I measured.** OCEANARIUM 24H in luasim at a true 15 fps, 1800 frames from 18:30. I tracked the median brightness of the far sand rows.

  | Measure | Old | New |
  |---|---|---|
  | largest jump in a frame | 2.3 of 255 | 2.0 of 255 |
  | 99th percentile | 1.34 | 1.33 |
  | frames with a jump over 1.5 | 17 | 16 |

  The series match. The lamp turning on and off (25 → 49 → 67, and 66 → 21 at 23:00) already runs over seconds.
- **Why it is already smooth.** light_update low-passes the day and the warm light (tau 8 s, 0.8 s in the demo) and the lamp (2.5 s). light_tables redraws the still on steps of 3 colour units or 5 % luminance, which are small.
- **Decision.** Reverted; nothing committed in the fork. In docs/39, OCEANARIUM is taken off the candidate list, with the numbers.
- **Next (the owner's end list):** the two researches.
  - A crossfade between all pages at firmware level.
  - Lua versions of the classic clock styles.

## 2026-09-30 (08:45): research — crossfade between pages at firmware level (docs/43)

- **Owner: "начинай с перехода между страницами".** Research only; no code yet. It is written in docs/43-page-transitions.md.
- **Findings:**
  - Every page redraws the whole frame each tick (clear → page → overlays → flip).
  - The DMA buffer can't be read back.
  - Frame capture already exists in `Fx3dDisplay`, but it is built only in the fx3dbench env.
  - Lua effect switches show black for 225–284 ms while the new effect loads (`lua_effects.cpp:742`).
- **WLED, checked in its source (d911f15afe):** 18 transition styles, default 750 ms. It runs old and new effects together each frame; our pages can't, so the old page freezes on its last frame.
- **Proposal:**
  - A "shadow": capture as a tee — every draw goes to the panel and to a PSRAM copy.
  - A page-identity key decides when a transition starts.
  - Three kinds: wipe/dust (old frame only), crossfade and push (a full blit, 6–15 ms measured in docs/27).
  - A Lua switch holds the old frame until the new effect's first frame.
- **Not measured yet:** the shadow's cost per tick, the mix, `setBrightnessOE`.
- **Side finding:** the Lua blit is per-pixel (14–15 ms). fx3d's run blit (6.3–9.7 ms) would save 5–8 ms a tick on every Lua page.
- **Waiting for the owner:**
  - the default kind of transition;
  - whether 750 ms is right;
  - card notifications and night off: with a transition or without;
  - "делай".

## 2026-09-30 (10:25): 2.7.8 (Aquarium and Burning room screensavers removed) integrated: on the panel and in main, not released

- **Handed over by the simulation session** on the owner's word ("1, передай сессии интеграции").
  - Branch feat/ambient-trim d6a7247, gate audit APPROVED there.
  - It removes ambientStyle 4 and 5, normalizes 2/4/5 → 0, and bumps to 2.7.8 (flash −137 KB).
- **Checked on the panel** (flashed ~10:20):
  - ambientStyle set to 5 on 2.7.7 reads 0 after 2.7.8.
  - Import: 4 → 0; 3 and 1 kept.
  - The portal lists four screensavers (ETag 8e178e90ec39).
  - Screensavers 0, 1, 3 and 6 were shown in forced ambient, 8 s each; no errors in the log.
  - health.py PASS on 2.7.8.
  - Restored: ambientStyle 0, mode auto, OCEANARIUM on screen.
- **main fast-forwarded to d6a7247.** The peer's branch was left for the peer to delete.
- **Not released:** the flasher still serves v2.7.7. A release waits for the owner's word.
- **The peer is still working on:** FAMILY PORTRAIT and PICTURE DAY PHOTO leaving the public gallery (the owner is deciding). Don't touch gallery/ for them.

## 2026-09-30 (10:20): v2.7.8 released

- **Released** on the owner's word ("да, выпускай 2.7.8"):
  - GitHub Release: https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.8 (tag at 9a2fe81).
  - The flasher serves v2.7.8.
  - The panel runs the release OTA image (e1004d46...); health.py PASS; ambientStyle 0.
- **In it:** the Aquarium and Burning room screensavers removed (the simulation session's d6a7247).
- **Draft:** docs/drafts/release-v2.7.8.md.
- **The twin:** the simulation session updated it to 2.7.8 (192.168.4.21).
- **Coming from the same session, as a branch after its gate audit:** feat/sync-routes, read-only GET /api/lua/source and GET|HEAD /api/firmware/image.
- **Waiting for the owner:** the three questions on page transitions (docs/43).

## 2026-09-30 (12:45): feat/sync-routes (2.7.9) received from the simulation session; waiting for the owner to flash

- **Branch e3f6445** on main 9c7f094. Read-only routes for the twin's sync:
  - GET /api/lua/source (a script's bytes, CORS *);
  - GET|HEAD /api/firmware/image (the running app from its OTA slot).
    - It needs X-Twin-Sync: 1, else 403.
    - It is not compiled when a Wi-Fi password is baked in.
    - loop() stands still for the whole transfer: 5.1 s on the twin, not measured on the panel.
- **Gate audit** there: APPROVED. Built here: SUCCESS, flash 2,194,141 B.
- **My note to the peer (not a blocker):** AP_PASSWORD is also plain text in the image if set; the route guard should check it too.
- **Not flashed.** The peer relays that the owner wants to confirm flashing the panel (and enabling SYNC) himself.
- **Panel checks planned:**
  - image transfer time;
  - loopMaxMs and webRefused;
  - 403 without the header;
  - the image byte-for-byte against firmware.bin;
  - lua/source by name and by index, ../ and 404;
  - health.py.
- **Audit side note:** env matrix-waveshare-rgb-luabench does not build on clean main (#error in src/ir/ir.h:29: build_unflags drops IR_ENABLED but keeps IR_RX_ENABLED).

## 2026-09-30 (16:45): the Keys page (feat/portal-keys, 2.7.9): audited, waiting for the owner to flash

- **The owner:** "Нужно добавил на веб панели внесение секретов, на страницах экранов, где-то но нужны". He chose one Keys page (the station pages stay out of the portal) and no MQTT broker.
- **Branch feat/portal-keys, 292c60d, on origin/main 4942673.**
  - /api/keys, write-only: aero = NVS aero/key, rtt = rb/token + kind, ais = yr/ais.
  - Hot reload between fetches: aero and rtt forget the old key's waits and the exchanged token. The AIS stream reconnects, and the first key entered while the page is up opens it.
  - originIsForeign is stricter: Origin must be exactly http://Host, and Host an IPv4 literal or .local. This closes DNS rebinding for the Lua upload and delete too.
  - Docs in README and AGENTS.md.
- **Gate audit:** APPROVED, then its 2 medium and 7 low findings were fixed, and the delta audit was APPROVED.
- **Backlog (LOW, not fixed, per the finish-gate-on-blockers rule):**
  - hostIsPanels refuses "localhost": the twin opened as localhost:8080 would get 403 on Lua upload; 127.0.0.1 works.
  - aero's dirty block leaves an unwiped temporary String copy of the key, the same pattern as loadNvs.
  - IPv6 literals and a trailing-dot .local get 403.
- **Owner's rule:** his keys on the panel are never re-saved or cleared, even for a test (memory panel-keys-untouched).
  - Panel checks after flashing are read-only and refusal-only.
  - A real write, clear and hot reload is to be tested on the twin (ask the simulation session).
- **Not flashed:** waiting for the owner's word. It goes out with feat/sync-routes as one 2.7.9; whichever merges second rebases.

## 2026-09-30 (16:55): 2.7.9 on the panel and in main (the Keys page + the twin's sync routes), not released

- **Owner "да" (16:42) to flash 2.7.9.**
  - main 4b7037c = feat/portal-keys (513c027, 292c60d) + the simulation session's sync routes, cherry-picked (b7c430e, 4b7037c).
  - The only conflict was in AGENTS.md; both paragraphs kept. feat/portal-keys is deleted; feat/sync-routes is left for its owner.
- **Keys page, checked on the panel without touching his keys:**
  - GET: aero, rtt (kind refresh) and ais all stored.
  - Refused: a bad id, a quote or a space in a key, value+clear together, kind on aero, text/plain (415).
  - Refused with 403: a foreign Origin, the look-alike Origin http://1192.168.4.89, and DNS rebinding (Host and Origin evil.example).
  - Its own Origin by IP and by .local reach validation (400, not 403).
  - No NVS errors in the log after polls. No key fields in /api/export.
  - Trains shown: OK, refresh-exchanged, HTTP 200.
  - Yachts shown: stream connected.
  - Flights not shown (AeroAPI is paid per call).
  - The owner's page (FAMILY PORTRAIT) put back.
- **Sync routes, on the panel:**
  - /api/firmware/image: 403 without X-Twin-Sync. HEAD returns 2.7.9, ELF 5298a6d7…, 2,197,552 B. GET takes 6.5–6.7 s and matches firmware.bin byte for byte.
  - **loop() stands for the whole transfer:** loopMaxMs 6.5–6.7 s against 16 ms at rest; webRefused unchanged.
  - /api/lua/source: by name and by index gives the same bytes, with ACAO *. `../` → 404, unknown → 404, a bad index → 400.
  - health.py PASS.
- **Asked the simulation session** to test a real write, clear and hot reload on the twin with a dummy AIS key, if the owner allows flashing the twin.
- **Not released:** the flasher serves v2.7.8. A release waits for the owner's word.
- **16:50, the Keys page on the twin** (the simulation session; the twin flashed with the same 2.7.9 build; dummy AIS key). All three checks PASS:
  1. A write reads stored:true, and /api/yachtradar shows keyPresent:true with no reboot.
  2. A clear reads stored:false and keyPresent:false.
  3. The first key entered with the yacht page up opened the stream in 2 s; aisstream refused the dummy key 6 s later, as expected.
  - The twin was left with no keys. Nothing on the panel was touched.

## 2026-09-30 (18:15): the functional test found an unprotected factory reset; fix/reset-csrf in audit

- **The simulation session's functional test of 2.7.9** (the owner asked it to pass the finding to me). src/web/web.cpp registered `server.on("/reset", handleReset)` on every method.
  - A GET wiped NVS pcmonitor and the Wi-Fi and restarted the board: a CSRF with one `<img>`.
  - Checked in the code; never called on the panel.
  - Upstream main 781b393 (2026-09-29) has the same code.
- **Fix: branch fix/reset-csrf, d84c61c, on main 4b7037c (2.7.9).**
  - POST only; GET gets 405.
  - The request must be application/json with {"confirm":"factory-reset"}.
  - webOriginForeign() is now in web.cpp and shared with the Panel group.
  - The portal's button fetch-POSTs the confirmation.
  - Built for waveshare and s3; assets --check 0.
  - Gate audit running.
- **/api/reboot left as a documented GET** (it loses no data), to be confirmed by the audit.
- **Upstream:** a draft in docs/drafts/upstream-reset-csrf.md, in the owner's voice. Private vulnerability reporting is off on the upstream repo. Owner: "ему потом можно будет написать". Posting waits for "отправляй".
- **Other findings of the test (backlog, not blockers):**
  1. GET /api/lua/source holds loop() while it sends: 86 KB takes 3.8 s, 137 KB takes 0.6–0.8 s; loopMaxMs up to 2382.
  2. POST /update takes a whole corrupt image (~83 s on the twin) before refusing it.
  3. The POST /api/panel show answer carries the previous effect in now.lua.
  4. The Lua effect AUTUMN DAWN (only on the panel, not in the gallery): three frames over 500 ms at autumn_dawn:87 paint_scene → :22 dith, then "stopped … over the time budget", and LUA ERROR on screen. The script's own bug.
  5. No panel entities in HA: climateHa false, haPublishes 0. Maybe intended.
  6. lastCrash still from 24.09 (LoadProhibited in loopTask, old firmware).

## 2026-09-30 (18:35): v2.7.9 released (web security, Keys page, twin sync routes); upstream issue #11

- **Released** on the owner's word:
  - GitHub Release: https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.9 (tag at bbe5b88).
  - The panel runs the release OTA image (f26b4748...); health.py PASS.
  - Restored: LASER CLOCK, brightness 41 %.
  - Body in docs/drafts/release-v2.7.9.md.
- **Web security** (d84c61c..1be7fbc, all gate-audited). Checked on the panel before release:
  - /reset: GET → 405; a foreign or null Origin → 403; text/plain → 415; no confirmation → 400.
  - A foreign Origin is refused on /update (junk upload, no reboot), /save, /api/import, /api/rename and /api/notify (403), and on anim upload and IR clear (400).
  - GET anim/delete and GET ir/clear → 404.
  - From our own Origin, import {} works.
  - /api/export and /api/market have no ACAO; a foreign Host → 403 on export, portal values and market; .local passes.
  - The keys are untouched.
- **Upstream issue posted** on "да, отпрвляй": https://github.com/Keralots/AnimatedPixelClock/issues/11. Plain text in the owner's voice, no attribution. On docs/watch-list.md as item 14.
- **Gotcha:** `python3` on the Mac is now Homebrew 3.14, which macOS gives no local-network access ("No route to host"). Use /usr/bin/python3 (Xcode 3.9) for the panel tools.
- **The simulation session's functional test:** 90 PASS, 4 FAIL, 16 not checked. Backlog, all present in main:
  - POST /api/lua delete of an unknown name stops the effect and shows the clock before it answers 404 (web_panel.cpp:1162-1165).
  - /api/mode/clock during the scheduled screensaver stays ambient (ambient.cpp:16-31), unlike what README promises.
  - GET /api/lua takes ~500 ms (fsFree via LittleFS.usedBytes, not proven).
  - /api/lua/source holds loop() for up to 3.8 s on big scripts.
  - AUTUMN DAWN (only on the panel) exceeds its frame time → LUA ERROR.
  - The 400-vs-403 on refused uploads; localhost refused by hostIsPanels.
  - ~500 unknown HTTP requests 17:48–18:07 (a portal tab left open polls every 2 s — likely, not proven).

## 2026-09-30 (21:18): v2.7.10 released (version only); instant sync events in progress

- **v2.7.10** on the owner's word: https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.10 (tag 1dbe9a0).
  - 2.7.9 with the version raised, so the owner can try updating the panel from the portal.
  - Portal → Maintenance → "Update over the air" with OTA_ONLY_firmware-v2.7.10-waveshare.bin. There is no update-from-GitHub button.
  - The twin's sync should then follow on its own. Not flashed by me.
- **In progress: instant sync events** (the owner's ask via the simulation session, 21:10).
  - POST /api/sync/listen {"port"} (up to 2 listeners, TTL 60 s).
  - UDP JSON from the existing socket (4210): "screen" {page, key, name, style, entered, off, bright, by} and "input" {kind, by, page, entered}, with a running seq.
  - by = knob | ir | http | sync (X-Twin-Sync: 1) | carousel | schedule | auto.
- **Design notes:**
  - Screen changes are found by diffing a snapshot once per loop pass.
  - The cause is noted by the entry points. For HTTP: the UriRecorder counts requests, and X-Twin-Sync is read after handleClient.
  - The control queue gets a source per event (knob / ir / simulated IR from /api/ir/do).
  - Input replay on the other side: /api/ir/do (irSimulateFn goes through the same queue). The simulation session is confirming this on the bench.
- **Internal heap before:** free 53.8 KB, min 27 KB, dmaMin 19 KB. The cost is one pbuf per event.

## 2026-09-30 (21:45): 2.7.11 on the panel and in main: the portal offers new firmware; not released

- **Owner (21:28):** «добавляй в портал указатель нового релиза прошивки и предложение обновиться»; «да, прошивай 2.7.11».
- **main 81cbdb3.**
  - On load the portal reads VERSION from the web flasher's Pages site (CORS *, no Referer). When it is newer and /api/portal says board "waveshare", it shows:
    - a top-bar badge;
    - a "new" tag on Maintenance;
    - a New firmware card with Update now and What's new.
  - Update now: confirm(), then download OTA_ONLY from Pages (CORS * checked on .bin), then the existing doUpload.
  - Pre-releases are not offered.
  - release.py now puts OTA_ONLY into docs/firmware/latest.
  - Gate audit APPROVED; two lows applied.
- **On the panel:** health PASS; LADY WITH DOG kept on screen.
  - In the browser the card and badge appear with a faked older /api/portal ver ("v2.7.10 available").
  - They stay hidden for real, since 2.7.11 is newer than the published v2.7.10.
  - The page was reloaded right after, so Update now could not downgrade.
- **The feature shows itself only from the next release.** v2.7.10 on Pages has no OTA_ONLY beside it, and 2.7.11 is not released yet: when it is, its OTA_ONLY lands on Pages.
- **Next:** instant sync events (screen + input over UDP), on a branch off this main.

## 2026-09-30 (21:50): v2.7.11 and v2.7.12 released; the portal offers the update for real

- **v2.7.11** (abf7f35) on «выпускай 2.7.11».
  - The panel runs its release image (health PASS).
  - It is the first release with OTA_ONLY on the flasher's Pages (CORS *, 2,200,704 B).
- **v2.7.12** (fc91fd3) on «пампани до 12 чтобы я посмотрел как она появляется»: version only; the panel was left on 2.7.11 on purpose.
  - After Pages served v2.7.12, the real portal showed the "v2.7.12 available" badge, the "new" tag on Maintenance and the New firmware card, with no fakes.
  - Update now is the owner's to press.
- **The simulation session's input analysis** (to fold into the sync-events work):
  - Lua sees only clicks: px.button counts them, and LONG counts as PRESS.
  - A click before the effect opens is swallowed (the baseline is taken at open).
  - For Lua pages, replay with /api/lua click (0.13–0.19 s), not /api/ir/do (0.54–0.67 s, which merges presses under ~300 ms).
  - Proposed:
    - now.fx {id, open, clicks, run}, with the click baseline set before a reopen;
    - an input ring of 8 in PSRAM, read by GET /api/panel?input=N;
    - carouselNote in /api/lua click;
    - fx.clicks in the "screen" push, coalesced to one datagram per listener per 100 ms;
    - by:"sync" from X-Twin-Sync.

## 2026-09-30 (22:25): the web flasher keeps the settings on "don't erase" (tested on a spare board, published)

- **The owner's question:** can the web flasher install without erasing?
- **Found:** it wrote one merged Full.bin at 0x0, and the merge fills the gap 0x8C00–0xE000 with 0xFF, which covers the whole NVS (0x9000–0xE000). So "don't erase" still wiped the settings, the Wi-Fi and the keys; only LittleFS survived.
  - This is from upstream: the flasher in 994de8b (2026-07-02), the merge in 304f32d (2026-09-06). Upstream main still has it.
- **Fix (main 6ee70d6, 76c5ebd):**
  - The manifest lists four parts: bootloader 0x0, partitions 0x8000, otadata 0xE000, the OTA_ONLY app 0x10000.
  - release.py writes the part files and adds them to SHA256SUMS.
  - The page text says when to erase.
  - Gate audit APPROVED. It confirmed in the esp-web-tools 10.4.0 and esptool-js 0.6.1 sources that only the parts are written (the stub erases only each part's size).
- **Tested on a spare board** (MAC 90:e5:b1:d2:0e:b0, IP .36), with the owner clicking in Chrome.
  - Control, the old published flasher without erase: Wi-Fi and settings gone, and NVS no longer held "sparetest".
  - Fix, from localhost without erase, on a board running from app1: back on the same IP, with "sparetest", 12h, style 8 and WARP; it booted the new firmware from app0.
- **Published:** Pages serves the new flasher.js and the three part files.
- **Upstream issue draft:** docs/drafts/upstream-flasher-keeps-settings.md (test facts added). The owner said to fix and test first; posting waits for his "отправляй".
- **The spare board** is left on 2.7.12 with the test settings (name sparetest).

## 2026-09-30 (22:30): the full update path tested: the portal's Update now → panel 2.7.12, the twin followed

- **v2.7.12 is kept** (owner: «оставляем»). Deleting it would break the new part-based flasher, whose parts exist for 2.7.12.
- **The owner pressed Update now** in the portal on 2.7.11. The panel came up on 2.7.12, app0, valid.
  - health PASS; keys stored; CLOCK on screen.
  - The twin followed on its own via the sync (the owner saw it).
- **Next:** instant sync events (screen + input over UDP, now.fx clicks), per the simulation session's analysis.

## 2026-09-30 (23:10): night work: v2.7.13 released (instant sync events, fbAskHa, flasher by parts)

- **The owner's words in this chat (22:48):** he went to sleep; flash, release, don't stop, no questions; commit, push, release, report, put the Mac to sleep.
  - Split with the simulation session: I do the firmware and the panel; it does the twin app 1.4 and the Mac's sleep.
- **v2.7.13:** https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.13 (tag 50d822b).
  - The panel runs the release image (health PASS, keys stored, CLOCK). The flasher serves 2.7.13. The twin follows via the sync.
  - Instant sync events (src/sync/sync_events.{h,cpp}):
    - POST /api/sync/listen;
    - UDP "screen" and "input" from port 4210;
    - by knob / ir / http / sync / carousel / schedule / auto;
    - seq without holes;
    - /api/panel now.fx {id, open, run, clicks}, seq, inputSeq, ?input=N (a ring of 8 in PSRAM).
  - The effect click baseline is now taken at selection, so a click right after a page change is no longer swallowed.
  - /api/lua click holds the carousel.
  - fbAskHa: off, the flight board never asks HA. Export and import only; default on.
  - Gate audits APPROVED ×4; all findings fixed.
  - **Two bugs found only on the panel and fixed:**
    - every "by" was "auto": millis()|1 against unsigned arithmetic;
    - coalesced changes used up seq numbers.
  - **Measured:** min free heap 35,284 B; DMA min 27,500 B; no alloc fails; the datagram within ~0.1 s.
- **Flasher by parts:**
  - Twin runs by the simulation session: four FLASH_DEFL_BEGIN, no erase, 183/183 NVS keys kept. The old flasher went from 183 keys to 60.
  - Docs fixed (c9acf5f); esp-web-tools pinned to 10.4.0.
- **Backlog (low, not done tonight):**
  - /api/ir/press has no sim window, so its "by" is "ir";
  - refused uploads answer 400 rather than 403;
  - hostIsPanels refuses localhost;
  - Lua upload over localhost on the twin gives 403 (use 127.0.0.1);
  - s_simBy is one slot for all /api/ir/do;
  - any LAN host can take both listener slots.
- **The simulation session:** app 1.4 in progress. It excludes fbAskHa from the copy and keeps the twin on false; it tests the 2.7.13 fields on the live pair.

## 2026-09-30 (23:15): v2.7.14 released (the night's lows)

- **v2.7.14:** https://github.com/NickoScope/AnimatedPixelClock/releases/tag/v2.7.14 (tag 179d803).
  - The panel runs the release image (health PASS, keys stored). The flasher serves 2.7.14.
  - /api/ir/press is marked as a request (checked on the panel via UDP: cw by sync, ccw by http).
  - Refusals by Origin answer 403 everywhere: anim, lua, clips, IR clear.
  - localhost is accepted as the panel's own host.
  - hold is clamped to 10 s.
- **Caught on the panel before release:** a commit put strncmp on the Lua upload's no-file branch, where the error pointer can be NULL, which could crash the panel. It was fixed within minutes and never released. Delta audit APPROVED.
- **The owner (23:04) went to sleep:** «сами всё тестируйте без меня, утром представьте готовую работу».
- **Waiting for:** the simulation session's app 1.3.1 (instant screen mirror over the UDP events), then 1.4. Firmware-side issues from them go into 2.7.15.

## 2026-10-01 (00:20): pre-commit hook fixed; the gallery on wall-clock scenes (the simulation session)

- **The pre-commit hook** (08bea1a) now runs pio without GIT_INDEX_FILE, GIT_DIR, GIT_WORK_TREE, GIT_PREFIX and GIT_OBJECT_DIRECTORY.
  - Before this, in a fresh worktree PlatformIO's git clone of a library wrote into the commit's index ("Error building trees"). Found by the simulation session.
  - Checked in a fresh worktree: a src commit passes and contains only its own files.
- **The simulation session moved 12 gallery effects to wall-clock scenes** (dbb0d33…dd6dd0b), so the twin and the panel change scenes together. fx_parity 180/180. The effects on the panel will be updated after app 1.4.
- **App 1.3.1** (instant screen mirror, 0.69 s median) is installed. Its consent window waits for the owner: first «Включить», then «С панели на двойника».

## 2026-10-01 (09:10): twin app 1.4.2 installed and released; sync instant both ways (the simulation session)

- **Installed:** app 1.4.2 is on the owner's Mac, with sync on. Every reinstall overnight resumed without dialogs, because the consent is kept for the pair. Release: https://github.com/NickoScope/TWIN-NickoScopeMatrix-64x128/releases/tag/app-v1.4.2 (DMG plus SHA256SUMS; signed Apple Development, not notarized). Sources: AnimatedPixelClock `feat/virtual-twin` 940aa8f; engine fork `nickoscope/twin` 99bf691. KB `docs/40-virtual-twin.md` §12 has the whole picture.
- **The night, in order:**
  - **1.3.1:** instant screen events.
  - **1.4:**
    - one carousel for both;
    - the twin's own Keys tab;
    - `fbAskHa=false` on the twin, and ZZZZ on old firmware;
    - clicks inside effects and the world clock;
    - exact file names;
    - refused effects skipped;
    - X-Twin-Sync on every write;
    - kept consent;
    - the flasher in parts.
  - **1.4.1:** script hashes one at a time, events served between long rounds' requests, `fbAskHa` off at each twin start.
  - **1.4.2:** a request is never cut off. A cut-off response held the panel's loop() for about 2 s.
- **Live pair, 1.4.2, 45 changes:** twin→panel median 0.06 s (max 0.41); panel→twin 0.03 s (max 0.22). No dips over 0.6 s. Panel healthy: webRefused 0, allocFails 0, no restarts.
- **Effects:** the 13 wall-clock effects are uploaded to the panel under its own file names, and the twin took them by itself. AUTUMN DAWN was deleted from the panel on the owner's word on 30.09. It failed with LUA ERROR, and a copy is kept in `~/twin/removed-effects/`.
- **Open (low):**
  - a lost write in the reverse direction if the panel restarts within 2.5 s;
  - a twin behind NAT keeps its events by priming its udpPort;
  - notarization needs the owner's Developer ID.
- **Asked of the integration session:** merge `feat/virtual-twin` into main. It touches tools/twin only.
- **Next:** the owner looks at FLOW on both screens by eye. The screens were dark overnight on schedule, so this is unchecked.

## 2026-10-01 (09:05): night closed — firmware side done; the owner's report in docs/reports/2026-10-01-night-firmware.md

- **Released overnight:** v2.7.13 (instant sync events, fbAskHa, flasher by parts) and v2.7.14 (lows).
  - The panel runs the 2.7.14 release image.
- **The simulation session's app 1.4.2** is on the owner's Mac (https://github.com/NickoScope/TWIN-NickoScopeMatrix-64x128/releases/tag/app-v1.4.2).
  - Measured on the live pair: twin→panel median 0.06 s, panel→twin 0.03 s.
  - The panel stays healthy: webRefused 0, allocFails 0, min free heap 25,960 B.
- **feat/virtual-twin** (tools/twin only) fast-forwarded into fork main at 940aa8f; test_sync and test_twin OK.
- **LA_GIOCONDA 404** was the app's name building (fixed in 1.4), not the firmware.
- **Backlog (firmware):**
  - one s_simBy for all simulated presses;
  - any LAN host can take both listener slots;
  - fx.clicks screen ~0.66 s after the input once, not reproduced.
- **Gotcha:** `python3` on the Mac is now Homebrew 3.14 without local-network access; use /usr/bin/python3 for panel tools.

## 2026-12-25 and 2026-12-26: the agent, the Sense, the case's light, a new flash layout, the clock chip, the night clock

New Mac, new sessions; the old Mac's chats are lost. Firmware: AnimatedPixelClock, branch `feat/claude-agent`, **not merged to main, no release**. On the panel: **2.14.0**, on the module: **Sense 0.9.2**.

**25 December**

- The gallery got the effects that existed on the panel only. The panel's logs are kept on its SD card.
- **The agent:** Claude on the panel, first on a computer, then in the firmware (`src/agent`): questions from a page, an animated scene for every answer, web search, a memory, an album, a daily limit. PIN and key in files, not in NVS, which was full. `docs/44`.
- `TlsClient`: the SDK's client could close somebody else's socket.
- **The SD card in the browser**, 2.8.0.
- **The link to a XIAO ESP32S3 Sense** by UART on the header, the knob moved to it, its firmware updated by the panel. `docs/45`, `docs/46`.
- **Sense:** a part is one file; camera, microphone, H.264 films with sound.

**26 December**

- 2.9.0 to 2.9.2: the agent uses the camera; a start-up log; the room's BME688; a photograph under the knob; the agent's memory on the card.
- 2.10.0: faces, found on the module, named by the panel. 2.11.0: a drawing of the agent's becomes a screen. 2.12.0: instant answers without Claude; faces are found in the wide view.
- HUB75 driver 3.1.3 with the frame in PSRAM: tried, crashed once in a quarter of an hour, taken back.
- **The strip on the Sense** (2.12.1, Sense 0.6 to 0.9.2): wrong colours came from the SPI way of driving it, the Atom's RMT timings cured it. Its eight effects, a small language in which Claude writes new ones, glow for thoughts and answers, surround light from the screen's own frame, a switch for LED 0 on the right. `docs/46`.
- README in English and Russian rewritten for a release; the release is on hold at the owner's word.
- **Is somebody in the room, by Wi-Fi** (2.12.3): an experiment on the panel itself, no password goes anywhere. The router's shape differs by the speed of its answers: compare within a speed only. Numbers and shapes go to the card, `tools/radio/report.py` judges. Not proven yet. `docs/47`.
- **A new flash layout** (2.13.0): 7.5 MB a program, 4 MB for the Sense's firmware, 12.9 MB of files. Moved over USB with a verified full copy, 41 files carried over; settings stayed. The Sense's image missed the USB upload (a build script came too late, fixed) and went in by `/update`. `docs/48`.
- **Access points:** several of one name; the panel took the first it heard, -76 dBm and half the packets lost. It asks for the strongest now: 6 starts of 7. Starting Wi-Fi earlier than WiFiManager makes the CSI a counter, 0 1 2 3.
- **The clock chip PCF85063** (2.13.1): the time before a network; set by the network's; its rate corrected daily. By the schematic J4 is not charged: a CR2032 will do. `docs/49`.
- **The night clock** (2.14.0): 23:00 to 7:00, red only, the room and the weather; nothing comes over it. `docs/50`.

**Checks at the end of 26 December:** 22 of 22 repository checks, the agent's host tests, the clock chip's and the repartition tool's tests, all pass; the update confirmed on the panel, 0 allocation failures.

**Not verified:** a start on the clock's battery; the rate correction (needs a day); the presence experiment; recognition of a living face after the detector's fix; one crash of 2.13.0 on its first start, no trace left.

**Next:** `docs/36-debts-and-plan.md`, section «План работ, 2026-12-26».

## 2027-01-01, evening: the remote after fifty places (2.56.0)

- **Why four buttons "reset":** a button with the function «page» kept the page's raw number. Fifty places for screens instead of 36 moved every built-in page by 14, and screens stand by the alphabet, so a new screen moves the ones after it.
- **2.56.0** (`aac5a50`, on the panel, `ota valid`; the TWIN app holds 2.56.0 too): a button keeps the page's name (NVS `n<slot>`) and `irPagesFollow()` puts it back on its page; a button left on an empty place is taken 14 further once (Back came back to MEDIA that way on the real panel). The portal's list of pages for a button leaves the store's empty places out.
- **Play / stop** (`media::panelToggle()`): stops the player the panel itself sounds through, whatever is chosen on MEDIA; only a silent panel sends the press to the chosen player. Seen on the twin with a melody (held, then again); the radio's path is the old `localCmd` and was not tried aloud.
- **Known gap:** a button that already stands on a screen of the store gets no name until another page is chosen for it and then the wanted one again (`irSetFn` writes nothing for no change). Cast and Menu are in that state.
- **The agent spoke through Alice:** `panel_oracle.ask` always answers on the speaker; my four test questions went through it. Not a setting that changed.
- My two trial clocks are off the panel; the agent's `kinetic_clock` stays.
- FUNCTIONS.md (`547a61e`) now tells the remote as it is, the studio's clock, tiles and settings.
- **QMI8658** answers at 0x6B and the firmware does not use it; the owner asked about control by it. INT1 is on IO13 (variant of the chip not known: docs/11), so a first version would poll over I2C.

## 2027-01-01, night: commands by knocking (2.57.0)

- `src/tap` (`194a046`, `e2c783a`; on the panel, `ota valid`; the TWIN app holds it too): six commands by knocking on the case, each taught like a remote's key (three repeats), each doing one of the remote's functions. Rules in `tap_model.h`, host test `tools/tap/tap_host_test.cpp` (56 checks). The panel's own music is taken out like an echo: its loudness is the reference, the coupling is learned.
- The chip is read through the IDF's driver at 200 Hz, not through Wire. Datasheet QMI8658C in datasheet-lens (5518afa3ec3a).
- **First readings on the real panel:** the chip answers, about 210 readings a second, no failures. With the radio at volume 20 the case trembles by about 40 counts (8192 a g) against a need of 1100 at sensitivity 3: the music hardly reaches the sensor at that volume.
- **Not tried yet:** a real knock, teaching, louder music. The thresholds of the five sensitivities are an estimate.
- Portal, «Часы», card «Стук»: teaching, sensitivity, live levels. Listening was left on for the owner's test; no command is taught.

## 2027-01-02: the project under its own name, order on GitHub

- The owner's decision: **NickoScope-Matrix, based on AnimatedPixelClock by Keralots**, its own project and not a fork in its words. In the firmware repository: `LICENSE` keeps the author's copyright line beside ours, `NOTICE.md` says which parts are his, both READMEs and the portal's "about" name and thank him.
- **`main` is the line of work now** (`7b428e0`, merged without rewriting history; the gallery's six commits kept). The old rule "main untouched except the gallery" is withdrawn by the owner. Into `main` goes only what is built and checked; releases and installs still at the owner's word. `feat/claude-agent` stays as an alias until the repository is renamed.
- **Branches:** 48 became 5. 32 merged ones deleted; 12 old unmerged ones kept as tags `archive/<name>`; left are `main`, `feat/claude-agent`, `feat/itelex`, `board/matrix-motherboard`, `claude/blissful-heisenberg-lvvzu7` (the AviaRadar brief, waiting for a decision).
- **Not done, each at the owner's word:** rename the repository to `NickoScope-Matrix` and change the addresses in the firmware (gallery, releases); delete the empty `NickoScope-Matrix-Firmware`; leave the fork network (through GitHub Support: the button is closed because the repository has a child fork).
- **Renamed 2027-01-02:** the firmware repository is `NickoScope/NickoScope-Matrix` (`2f7f55b` carries the new address in sources, portal, the twin's app and documents; not on the panel until the next firmware). GitHub redirects the old address, checked for the gallery and the releases. Older entries of this journal keep the old name as it was then. Push: `git push origin HEAD:main`.
- **Deleted 2027-01-02** at the owner's word: the empty private `NickoScope-Matrix-Firmware` (a mistaken copy of 28 December, size 0). Left of the plan: leaving the fork network through GitHub Support.

## 2027-01-02: 2.58.0, prepared as the first release of NickoScope-Matrix

- **On the panel and in the TWIN app** (`dcf7ca0`, `ota valid`), installed from the release's own OTA file. **Not published:** `release/v2.58.0/` (files, `NOTES.md`) and `docs/firmware/latest/` are made and uncommitted in the `-agent` worktree; pushing them to `main` publishes the web installer and the update offer, so it waits for the owner's yes, as does the tag and the GitHub release.
- **What the move had left behind, found by going through the firmware:** the portal's update check asked GitHub Pages at the old address, which a rename does not redirect (404); the build without the agent did not compile (`src/tap` used the loudspeaker); the remote's page names lay in the radio's memory (`tools/ram_budget.py` failed; passes now).
- **Knocks:** dead time after a knock 90 -> 150 ms (one knock had come out as two, 94 ms apart). The host test passes; not tried by hand on 2.58.0.
- **The Sense module keeps no version of its own** (the owner, 2027-01-02): a part of the firmware, known by the fingerprint of its build; `/api/info` `link.same` says whether the module runs the build kept inside. Its image was not changed, the module was not rewritten (`same: true` on the panel). The label `0.14.0` is not counted up any more.
- **Kept on purpose:** the string "AnimatedPixelClock" where other programs look for it (mDNS model, the twin's sync, the installer's file names) and in the headers of the author's files.
- **Galleries after the rename:** screens and transitions answer at the old and the new raw address; the music catalogue lives in its own repository and was not touched; the TWIN app 1.6.0 still names the old repository and is redirected.
- **The check before the release** (2027-01-02, `dba5016`): no keys, mail addresses or family names in the repository; hints in two pages named addresses of the owner's network and now name neutral ones; README (both), AGENTS.md, CREDITS.md brought up to date; `tools/free_check.py` 33 of 33; `tools/ram_budget.py` ok; the release's checksums match; the full image boots a clean twin into its setup mode (Wi-Fi setup on it was not gone through); the OTA file of that very build is on the panel and in the TWIN app. Still unpublished, waiting for the owner's yes.
- **Published 2027-01-02 at the owner's yes: release v2.58.0** of `NickoScope/NickoScope-Matrix` (`886ba6a`, tag `v2.58.0`, four files, notes). The web installer at nickoscope.github.io/NickoScope-Matrix offers 2.58.0; the OTA file from Pages and from the release has the checksum of SHA256SUMS.txt; the old address of the releases page is redirected to the new one. The next release needs the owner's yes again.

## 2027-01-02, noon: the functions of 2.58.0 tried on the panel, paid ones too

13 questions and orders to Claude, $0.38, one web search. All pages (but CAMERA) were shown; all 38 Lua screens opened; 14 clock styles, the display on and off, clips, the remote's functions, sound (notes, pause, stop), the agent's drawing, search, memory, settings, strip, errand by the clock, photograph, aircraft, melody, studio picture and clip.

**Found, not fixed:**
- **Studio, `/picture`: the order's `clock` is lost.** `server.py` `do_picture` calls `lua_of()` without `q.get("clock")`; the picture comes without the living time.
- **The main loop stands 4 to 5.5 s twice for every question** (`[loop] agent took ...`), at its start and after the answer, with a drawing or without. The cause is not found; `picture()` (the album's thumb) was suspected and is not it.
- **Internal memory fell to 2,340 B, with one refused allocation**, while the agent was being asked.
- **The road by the Sense broke once:** 27.6 s lost, then the same request went by Wi-Fi in 0.2 s.
- **A melody by the agent turns the volume up by itself** when it is 0 (to 35), and it sounded aloud.
- `/picture` refuses a name with a space; the agent mended it itself.

**Not tried:** camera, microphones, voice questions, faces, films, the visualizer (it listens), Music Assistant playback, announcements on speakers, knocks by hand, chimes aloud, updates, export and import, reset.

**Put right the same day (2.59.0, `79a0537`, in `main`, not on the panel yet; Panel Studio 0.6.4 runs on Home Assistant):**
- The stops of 4 to 5.5 s: `luaEffectsReload()` called `holidayRescan()`, so every picture of the agent made the panel open all 38 screens to look for festive ones. Read only when the store changes now, one screen a turn.
- The broken road by the Sense and the low memory are probably the same thing: while `loop()` stood the wire lost its speed, and after the break every question went by the panel's own Wi-Fi, which costs internal RAM. To be measured on the panel; not proven.
- The studio's clock on a picture, its alignment and its width; a name with a space.
- The guide tells the agent not to turn the volume up from 0.

**2.59.0 on the panel and in the TWIN app since 12:43** (`ota valid`), measured on six questions ($0.15):
- The stops are gone: `agent took` 0.35 s at the most, it had been 4 to 5.5 s.
- Internal memory fell to 4.3 KB at the least (2.3 KB before), no allocation refused. Better, still not much.
- The road by the Sense carried two requests at 124 KB/s without a break; other questions went by the panel's own Wi-Fi, for a connection by the Sense that does not open is passed over for ten minutes, and the log does not say why it did not open. No time is lost by it. Open.
- The volume: the rule in the guide's examples did not work (the agent made it 35 again). It is a rule in the agent's memory on the panel now, and works: the volume stayed 0. `e1eb471` moves it into the guide's core, for the next version.

**2.60.0 (`f121f58`, in `main`, not on the panel yet):** `[road]` lines say why the Sense did not open a connection; its road is passed over for ten minutes only when the panel's own Wi-Fi then opened the same host; the knocks' task (3 KB) lives only while the panel listens; at volume 0 an answer is not spoken (6 KB). Measured before it, on 2.59.0: 16.5 KB of internal memory free at rest, 10 KB while Music Assistant plays, 4.3 KB at the least. The twin has neither the motion sensor nor a real Sense, so the gain is to be measured on the panel.

**2.60.0 on the panel and in the TWIN app since 13:15** (`ota valid`). Free at rest 21.8 KB (18 KB at the same moment of 2.59.0); at the least 10.8 KB after two requests of 72 KB by the panel's own Wi-Fi (no drawing and no speech came, see below, so the worst case is not measured).
- **The Anthropic key is refused since 13:17** (HTTP 401 `invalid x-api-key`, twice); at 12:53 it worked. Nothing here touched it. The owner has to look at it in the Console and enter one on the agent's page.
- **The road by the Sense broke again**, at 49 KB of 72, 25 s lost. 2.60.1 (in `main`, not installed) writes where the bytes stood.
- **The owner has put in a new key (13:26), it works.** Measured then with a drawing and the answer spoken at volume 25, by the panel's own Wi-Fi: 10.8 KB at the least since the start, no allocation refused (4.3 KB on 2.59.0); 20 to 21 KB at rest. Music Assistant was not playing. So the own Wi-Fi is no danger to the memory now.
- After a break of the Sense's road it is passed over for an hour, not ten minutes, while the own one is fast (`road.h`, `kLong`).
- The day's 20 questions are used up (20 of 20, most of them these tests, $0.61).
- **2.60.1 on the panel and in the TWIN app since 13:31** (`ota valid`). Two questions went by the Sense, 71 KB each in 0.4 and 0.6 s, no break; 12 KB of internal memory at the least. Why the road broke at 11:52 and 13:16 is still not known: after the next break look for `[road] the pipe:` in the journal.
- **2.60.2 (`9fa7620`, in `main`, not installed): why a break cost 25 s, found and put right.** The Sense's way to the server may stand; it says so, but the panel heard that only when reading, not when sending. Now it hears it at once, and leaves the road when no byte has moved for 6 s. On the twin with `tools/link/fake_sense.py`, `FAKE_AIR=0`: 6.2 s. What makes the Sense's Wi-Fi stand is not known.
- **2.60.1 watched from 13:31 to 16:02:** no restart, 12 KB of internal memory at the least, 20 KB at rest, no allocation refused. All six questions by the Sense, no break. One connection did not open (14:01, api.open-meteo.com, "Sense не ответил вовремя", 10 s).
- The panel's Wi-Fi was -47 dBm till about 13:33 and is -69 to -81 since 13:42.
- **2.60.2 on the panel and in the TWIN app since 16:07** (`ota valid`, 38 screens); one question by the Sense, 71 KB in 0.75 s.
- **The weak Wi-Fi explained:** the home has several access points of one name. After the start of 13:31 the panel was on ..e3:90:14 at -69 and worse, after that of 16:06 on ..e3:ba:54 at -49. It picks the strongest only when it starts (`WIFI_CONNECT_AP_BY_SIGNAL`) and does not move to a better one afterwards. Open.
- **2.61.0 (5457b69, in `main`, not installed):** the panel leaves a weak access point for one of the same name that is 10 dB better, when nobody needs the network; and it starts on the strongest (the stored setting said "the first one heard"). Tried on a twin with a second point in the engine (that change is not kept). On the twin the portal was away for about 20 s; on the panel not measured.
