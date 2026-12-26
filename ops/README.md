# ops — automation for Kina Ra Kasari + The Gilded Hourglass (rebuilt 22 Dec 2026 after the old workspace was lost)
No secrets here: Composio auth is injected by the session proxy; Facebook Page tokens are fetched fresh and never stored.
- kpost.py spec.json out  -> Kina post (1080x1350) + story (1080x1920), design v3 dark, v6 logo (assets/logo_v6.jpg), Mukta fonts (fonts/).
- pub.py <dir>/<name> "<kina comment>" "<2nd page comment>" "<IG comment>" -> render, FB feed+story, likes/comments from both Pages, IG queued (fbcdn URL) and flushed.
- fb.py (photonow|story|like|comment|xengage|feed|imgurl|schedvideo|picture|pages) — Page 1541190739067748 only; 2nd Page only likes/comments.
- ig.py flush — posts queued IG items ≥46 min apart (state/ig_queue.json), comments once on each.
- wm.py outdir "query" n — Wikimedia Commons HD (≥1920) free-licence photos + credits.txt (Action API; may be rate-limited from cloud IPs).
- yt.py whoami|video|like|comment|list <kina|gilded> — YouTube via Composio proxy (resumable upload, thumbnail, playlist).
- video/mkvideo.py script.json out.mp4 short|long en|ne — piper TTS (/home/user/voices) + slow zoom photos + big captions.
- video/bumper.py — channel intro/outro; a {"bumper":"intro"|"outro"} scene in the script JSON inserts it (gilded/produce.py adds both by itself).
- reel.py <dir>/<name> "<comment>" "<2nd page comment>" — one Kina Reel to YouTube Shorts, FB Reels, IG Reels (queue) and TikTok inbox draft; re-run safe.
- gilded/produce.py dayNN — renders long + 3 Shorts from gilded/dayNN/scripts.json into /home/user/gilded_out/dayNN.
Setup on a fresh machine: pip install piper-tts; download piper voices en_US-ryan-high and ne_NP-google-medium from huggingface rhasspy/piper-voices into /home/user/voices.
- TikTok drafts: always give the user, in chat, the steps (Inbox > notification > Next), caption with photo credits, settings (Everyone, comments on, AI-generated content on, cover) and a first comment.
- Never wrap ig.py flush / pub.py / reel.py in `timeout`: a publish can take 3+ min, and a cut-off run leaves the post live but still queued without its comment. Run them in the background instead.
- AI animation (user's choice, 26 Dec): when no legal real photo/footage exists for a video scene, use a Canva create-video clip, engine h3max ONLY (no extra charge, but it uses the Canva plan's monthly AI limit: about 2 clips a month; used up until 1 Jan 2027, so one good clip per important story), style 3d-render, max 15 s and 5 shots per call; 9:16 for Shorts/Reels, 16:9 for long. Cut the shots with ffmpeg and use them as "img" (Kina) or footage/<cat>_N.mp4 (Gilded); stamp "AI animation". Real photos always come first.
  Never animate real people (also not as cartoons), victims or bodies, nor news events as if filmed: only objects, places, generic fictional figures. Say in the description/caption that some scenes are AI animation. Reuse old clips from /home/user/gilded_out/*/footage/*.mp4 when they fit; real photos of objects (old telephone, fingerprints, laboratory) also fill gaps. If Canva does not answer or its limit is reached, never buy an upgrade: use the dark title card and carry on.
