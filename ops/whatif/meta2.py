import json
V='Narration voice is AI-generated (synthetic voice): an AI clone of the creator\'s own voice.'; M='Music: "Dark Fog" by Kevin MacLeod (incompetech.com), CC BY 4.0.'; A3='Some scenes are computer-generated 3D animation.'; TX='Earth textures: Solar System Scope, CC BY 4.0. Materials: Poly Haven, CC0.'
N='Footage: NOAA Ocean Exploration (public domain).'; S='Footage: NASA (public domain).'
def w(n,title,d,tags,at):
    assert len(title)<100 and len(d.encode())<5000; m=dict(title=title,description=d,tags=tags,categoryId='28',lang='en',publishAt=at)
    if n in ('journey','survive'): m['thumbnail']=f'/home/user/blend/{n}_thumb.jpg'
    json.dump(m,open(f'{n}_yt.json','w'),indent=1)
w('jump','What if you jumped on other planets? 🚀 #shorts',f'The same jump on Earth, Mars, the Moon, Pluto, Enceladus and a comet. On the last one you never come back.\n\nWhere would you jump first?\n\n(Same push everywhere, real gravity, no heavy spacesuit. The long jumps are shown faster.)\n\n{A3} {V}\n{M}\n{TX}\n#whatif #space #planets #science',['what if','jump','planets','gravity','moon','mars','space','science'],'2026-12-30T15:00:00Z')
w('mars','Real camera: landing on another planet 🔴 #shorts',f'This is not animation. The Perseverance rover filmed its own landing on Mars on February 18, 2021.\n\nWould you have trusted a computer with this?\n\n{V}\nFootage: NASA/JPL-Caltech (public domain). {M}\n#mars #nasa #space #perseverance',['mars','nasa','perseverance','mars landing','space','rover','real footage'],'2026-12-30T18:00:00Z')
w('flags','Guess the flag without its colors! 🏳️ Only few get all 5 #shorts',f'Five flags, no colors. The last one is the hardest. How many did you get? Write your score in the comments.\n\n{V}\n{M}\n#guess #flags #quiz #geography',['guess the flag','flag quiz','flags','quiz','geography','countries','game'],'2026-12-30T21:00:00Z')
w('jupiter','What if you jumped into Jupiter? You never land 🪐 #shorts',f'There is no ground on Jupiter. A real NASA probe made this trip in 1995 and went silent after 58 minutes.\n\nWhich planet should we jump into next?\n\n{A3} {V}\n{S} {M}\n{TX}\n#whatif #jupiter #space #nasa',['what if','jupiter','space','planets','nasa','galileo probe','science'],'2026-12-31T00:00:00Z')
w('survive','How Long Could You Survive on Every Planet Without a Spacesuit?',f'''No helmet, no oxygen, just your normal clothes. We drop you on every planet and start the clock. On Venus you have about one second. On Jupiter you fall for hours and never land. And one moon of Saturn breaks all the rules.

Much of what you see is real: the camera of the Perseverance rover landing on Mars, the Sun, Jupiter and Saturn from NASA missions. The survival times are estimates, because nobody has ever tried this. The temperatures, pressures and speeds come from space missions.

Where would you go, with a good suit and a ticket home? Tell us in the comments and subscribe.

{A3} {V}
Footage: NASA, NASA/JPL-Caltech, NOAA Ocean Exploration (public domain).
{M}
{TX}

#planets #space #whatif #science''',['planets','what if','space','solar system','survive on every planet','venus','mars','jupiter','titan','nasa','science documentary'],'2026-12-30T19:30:00Z')
