# English channel: realistic Shorts and long videos (from 29 Dec 2026)
Daily: 4 Shorts + one video of 10 minutes or more, any topic that wins a large audience. The plan is in the nightly scheduled task.
## Setup (free tools only)
`python3.13 -m venv /home/user/bpyenv && /home/user/bpyenv/bin/pip install bpy` (Blender 5.3, Cycles). Copy this folder to /home/user/blend; `mkdir tex ph geo out clips`.
tex/: 8k_earth_daymap, 8k_earth_clouds, 8k_earth_nightmap, 8k_stars_milky_way .jpg from https://www.solarsystemscope.com/textures/download/ (CC BY 4.0, credit "Solar System Scope"). `python3 ph.py <asset> [2k|4k]`: photo materials and skies from Poly Haven (CC0).
geo/: satellite pictures, NASA GIBS WMS, layer BlueMarble_ShadedRelief_Bathymetry, EPSG:4326, 1620x2880.
Real footage (public domain, the most realistic of all): `python3 nasa.py find|get` (NASA library; Artemis II cameras, hurricanes from the station), `python3 sea.py name=id` (hundreds of NOAA deep-sea films on archive.org, ids start with noaa-oe-video-), archive.org for U.S. Air Force films. Look at a contact sheet first, then list the shots in a film file with cut.py (deep.py, fire.py; journey.py = the 12-minute model with an altitude meter): `python3 deep.py && python3 ../video/mkvideo.py deep.json deep.mp4 short en`.
## Make a film
<x>.py (SHOTS with kit.py, camera = the viewer's eyes) + <x>.script.py. Test: `/home/user/bpyenv/bin/python kit.py x.py 0 25 6 .1,.5,.9`, then `sh sheet.sh x 7 3`. Finish: `sh make.sh x` (about 4-9 s a frame, 12.5 frames a second: 35-60 min for a 40 s Short). Wide: `WIDE=1 sh make.sh x long 1920:1080`.
Fire and lava: keep the emission power near 1, higher turns pink-white. Quiz scenes: "min" in a mkvideo scene = shortest length in seconds (time to think). Subject in the upper 40 % of the picture, titles y 740-1040, captions y 1075-1265.
## Audit, 28 Dec 2026 (public feeds and vidIQ; about 1,700 videos, 170 channels)
- Views gained in 30 days: MrBeast 3.6 billion (533 M subscribers), Anaya Kandhal 3.2, Mindova 1.75, AuraShorts 1.18, Xenost 1.17, Mark Rober 0.75.
- Best recent Shorts: MrBeast "Guess The Flag" 265 M, "Trap Door Roulette" 220 M, "Turning A Kid's Drawing Into Real Life" 188 M; Khaby Lame 66 M; Mindova "They Didn't Follow The Crowd" 52 M; Justin Flom 47 M; NurSure shape game 44 M; Mark Rober "My Genius Invention" 38 M; ZHC "Guess The Right Color" 20 M.
- Best recent long videos: MrBeast "Drive Around Earth In Lamborghini" 154 M; Mark Rober "World's Most Dangerous Animals" 41 M; veritasium "quantum physics" 27 M, "Rogue Waves" 17 M; Kurzgesagt virus 11 M; fern 12 M.
- Shared: understood without sound in one second; a question the viewer can answer or an extreme goal; a visible countdown or prize; a clear end.
- What we cannot take over: real people, prize money, film and TV clips, children's songs. Kindness and ranking channels re-use other people's clips: less reach since 1 Oct 2026 and a strike risk. Big channels show demand, not what a new channel gets.
- Weak as Shorts: history 9 K, money 4 K, space facts without a story 15 K, size comparisons 19 K typical views.
## Topic bank (check the facts; take the strongest, not the next)
WHAT IF YOU: hole through the Earth (hole.py, made) | fell into Jupiter (jupiter.py, 31 Dec) | sank to the deepest point of the ocean | the Earth stopped for one second | opened a plane window | the elevator cable snapped | took off your helmet in space | stood in the eye of a tornado | fell into a volcano | the Sun went out (made)
GAMES: country from space (geo.py, made) | city from space at night (night.py, made) | flag with missing colours | everyday things seen very close | which planet is this | real or made up | which one is heavier
REAL FOOTAGE: rocket landing seen from above | hurricane flown through | the Sun's biggest flare | lightning seen from orbit | volcano seen from the space station
LONG: the deepest place on Earth metre by metre | falling into Jupiter | a journey to the edge of the universe | every way the world almost ended
MADE for 30 Dec: jump on six worlds (worlds.py, jump.script.py), Mars landing camera (mars.py), flags without colour (flags.py), jump into Jupiter (jupiter.py), long: survive on every planet (planets.py, survive.py). Render with rend.sh (background job, 2-h limit: start it again, finished frames are skipped), then chain.sh.
UPLOADED for 30 Dec: jump jdpZrswmlUk, mars qXsVddH6T20, survive (long) Hozrsa1EzVw, flags uPfcOmFXjxo, jupiter gCgAbRZZA34. Before: hole F7BNyGR0aTA, fire rTbhF5Jmf1c, journey (long) PZIT75n9aHM, geo Qte5y4rr7UY, deep TF1QDmsZj70.
MADE for 31 Dec: the Sun disappears (sun.py, sun.script.py; long: sunw.py, sunlong.py, sunlong_ai.json for ai.py), real eclipse from a NASA jet (ecl.py), countries by night lights (night.py), deep-sea creatures 2 (deep2.py). Run rend.sh, then chain2.sh, then sunlong.py + mkvideo long. Never run Blender and the voice at the same time.
UPLOADED for 31 Dec: sun JFqOxuQ2nmk, ecl IXBGMJq752A, sunlong XHA_AsCPJtQ, night QArmBrVM3R4, deep2 NH17sMhnzc8. Views on 31 Dec 08Z of the 30 Dec set: flags quiz 469, jump 101, mars 11, long 4, jupiter 2 -> more quizzes.
