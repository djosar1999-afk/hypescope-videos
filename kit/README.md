# HypeScopeTV video kit

Makes 1080x1920 Shorts with an English AI voice, music, captions and the periscope mascot.

1. `bash kit/setup.sh` (downloads about 0.5 GB, once per session)
2. In a work folder outside the repo, write `NAME.json` (bpm, roots, lines: `[scene, spoken text, caption or null]`) and `NAME.py` (one function per scene). Start from `kit/examples/`.
3. `export KIT=/path/to/kit; python3 $KIT/voice.py NAME; python3 $KIT/audio.py NAME; python3 $KIT/check_voice.py NAME`
4. `python3 NAME.py NAME still` draws two test frames per scene in `NAME/s_XX.png`. Look at them and fix overlaps.
5. `bash $KIT/render.sh NAME OUTPUT.mp4`

House rules
- 25 to 35 seconds, hook in the first 2 seconds, one idea per scene, 6 to 8 scenes.
- Spell numbers out in the spoken text, use digits in the caption.
- Keep drawings between y=250 and y=1320. Captions sit at y=1440. Below that YouTube covers the picture.
- `bot()` is the mascot: neck, look, lid, mood, arms, tilt, colour, hat. Vary scenes, colours and structure per video.
- Only original drawings. No film footage, logos, known characters, song lyrics or likenesses of real people.
- Every fact needs a source found that day. Figures on screen name their source.
- Give an opinion that follows from the facts, plus a HypeScore. Never claim to have watched, bought or tried something.
- Owner's view (2 Jan 2027): score stricter when a product for kids pushes a subscription, and say so in the take. Example: the cheeseburger phone went from 7 to 4.

Long video (once a week)
- 1920x1080, 5 to 8 minutes, about 750 to 1100 spoken words, 5 to 7 chapters. Copy lib.py to the work folder and change W, H, the caption and brand positions, and the zoom centre. Redraw the layouts for wide format; do not stretch a Short.

Publishing (only after the owner says yes to that video)
- Commit the mp4 to `shorts/` or `long/` as `YYYY-MM-DD-topic.mp4`, push to main, and give Metricool the raw.githubusercontent.com link.

Mascot name (open since 28 Dec 2026)
- The mascot has no name yet: viewers choose it. Do not give it a name in any video, title or comment.
- In about one video out of three, ask for name ideas, either as the closing question or as the first comment (for example "Our little robot needs a name. Ideas? 👇"). In the other videos the question is about the hype itself.
- The owner decides when there are enough good ideas. Once a name is chosen, replace this section with it.

Lessons from results (update when new numbers are in; early and based on few videos)
- 29 Dec 2026: "Harry Potter" (51 s, opens with the name of the subject) got about 710 views and about 14 s per view in a day. "Not really" (33 s, opens with a joke you must already know) stalled at about 115 views after 5.5 hours, with only a few seconds per view.
- So: within the first 2 seconds a viewer who knows nothing must see and hear what the video is about. Name the subject in the first sentence and show it in the first frame. Never open with an inside joke or with text alone; something must move from frame 1.
- 31 Dec 2026: "NeeDoh" (31 s, mascot, subject clear from frame 1) is the best so far: about 1,200 views in 18 hours, 51% stayed and 49% swiped away, average view duration 20 s. "12 grapes" (31 s, tied to that day) did as well: about 1,100 views in 5.5 hours, with the same watch time per view as NeeDoh. Watch time arrives later than views, so do not judge a video on it in the first hours.
- People who stay watch most of the video, so the first 1 to 2 seconds are the main problem. Aim for 65 to 70% stayed. Make the first spoken line at most 7 words, with the most surprising fact or picture first; start in full action (no empty frame, no slow fade-in), show the subject large, and change the picture within 1.5 seconds. Try a different kind of opening in each of the two daily Shorts and note which one, so they can be compared.
- No scene longer than about 4 seconds without a clear new picture.
- Watch time divided by all views is lower than YouTube's average view duration, because the views include people who swipe away. Never mix the two.
- 1 Jan 2027: after a day, "12 grapes" had 55.5% stayed and 16 s average view duration; "NeeDoh" had 51% and 20 s (both 31 s, both about 1,200 views). So the grapes opening held more people, and the NeeDoh middle held them longer. Combine both: open with something odd that happens to people, then keep a new fact or picture coming every 3 to 4 seconds.
