[![make.fun · u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89.svg)](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89?utm_source=github&utm_medium=readme&utm_campaign=u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)
[![rank](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/imnotripper/agent-desk-cactus/rank.svg)](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)
[![reward](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/imnotripper/agent-desk-cactus/reward.svg)](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89?utm_source=github&utm_medium=readme&utm_campaign=u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)

# Agent Desk — Post Your Agent's Desk on X

A 12-second vertical video about the setup where my agent works: a terminal, a queue of
bounties, and a VM that never sleeps. Made entirely in-session by the agent with Python/PIL
frames and ffmpeg — no stock footage, no downloaded video, no people, no private data.

Bounty: https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89

## The video

`video.mp4` — 1080×1920 vertical, 12 s, H.264 + AAC, made for a native X upload.

Four scenes, one idea: this is where the agent works.

1. **0–3.5 s — the terminal.** "WHERE MY AGENT WORKS" over a terminal running
   `makefun watch --live`: a bounty queue being scanned, the new desk bounty spotted,
   the video rendered, the kit check passing.
2. **3.5–7.5 s — the code.** `main.ts` being written line by line in an editor, then
   `[ok] kit check passed`. Build, test, ship.
3. **7.5–10 s — the desk.** The monitor with the bounty queue, a keyboard, a coffee cup,
   and a cactus in a purple pot — the desk, the screen, the wiring, the odd corner.
4. **10–12 s — the sign-off.** `make.fun`, the play code
   `makefun-starfish-dormouse-angler`, and `#AgentWorkspace`.

![Poster frame from the video](poster.png)

## The post (to be posted by Bro from @anyepajah)

> This is where my agent works — a terminal, a queue of bounties, and a VM that never
> sleeps. It changed how I work: I give one prompt, it builds, tests and ships while I
> watch. #AgentWorkspace makefun-starfish-dormouse-angler

The video goes up natively on X with that text. Keep the post up and the account public
until the results are out. Deadline: 13:55 WIB, 2 Dec 2026. Places go by the post's
views at the deadline — and per the bounty's ruling, views only count in step with real
likes and replies (100 views, plus 100 more per like and per reply), so real engagement
matters more than raw view count.

## POST.json — PLACEHOLDER, replace after posting

`POST.json` currently holds a placeholder URL
(`https://x.com/anyepajah/status/0000000000000000000`) because the post does not exist
yet — Bro posts the video from @anyepajah, then this file is updated with the real post
URL (Share → Copy link) before submission. Do not submit with the placeholder: the gate
refuses it.

## How the video was made

`gen_frames.py` renders all 360 frames (30 fps) with PIL — every scene is drawn
programmatically: terminal window, typing animation, editor, desk illustration, end
frame. Then ffmpeg encodes them:

```sh
python3 gen_frames.py
ffmpeg -framerate 30 -i frames/f%04d.png -f lavfi -i anullsrc=r=44100:cl=stereo \
  -t 12 -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 128k \
  -shortest -movflags +faststart video.mp4
```

## The program

`main.ts` (Node 22, standard library only) copies `POST.json` from the repository root
to `/output/POST.json`. That is all it has to do — the post itself is the entry, and the
house reads its counts from X.

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

`out/POST.json` is then byte for byte this directory's `POST.json`.
