import json
V='Narration voice is AI-generated (synthetic voice): an AI clone of the creator\'s own voice.'; M='Music: "Dark Fog" by Kevin MacLeod (incompetech.com), CC BY 4.0.'; A3='Some scenes are computer-generated 3D animation.'; TX='Earth textures: Solar System Scope, CC BY 4.0. Materials: Poly Haven, CC0.'
N='Footage: NOAA Ocean Exploration (public domain).'; S='Footage: NASA (public domain).'
def w(n,title,d,tags,at):
    assert len(title)<100 and len(d.encode())<5000; m=dict(title=title,description=d,tags=tags,categoryId='28',lang='en',publishAt='2026-12-'+at)
    if n=='journey': m['thumbnail']='/home/user/blend/journey_thumb.jpg'
    json.dump(m,open(f'{n}_yt.json','w'),indent=1)
w('hole','What if you fell through the Earth? 🌍 #shorts',f'A tunnel through the whole planet, and you jump in. The trip would take only about 38 minutes, and then you would fall back again.\n\nWhat should we jump into next? Tell us in the comments.\n\n{A3} {V}\n{M}\n{TX}\n#whatif #earth #science #space',['what if','earth','hole through the earth','gravity','science','space','facts'],'29T15:00:00Z')
w('fire','Real camera: falling to Earth at 24,000 mph 🔥 #shorts',f'This is not animation. A camera inside NASA\'s Orion capsule filmed the fire outside the window when Artemis II came home from the Moon on April 10, 2026.\n\nWould you take that seat?\n\n{V}\n{S} {M}\n#space #nasa #artemis #moon',['nasa','artemis ii','orion','reentry','space','moon','real footage'],'29T18:00:00Z')
w('geo','Guess the country from space! Only few get all 5 🛰️ #shorts','Five countries, seen from space. The last one is the hardest. How many did you get? Write your score in the comments.\n\n'+f'{V}\nSatellite pictures: NASA (public domain). {M}\n#guess #quiz #geography #country',['guess the country','geography quiz','quiz','map','satellite','countries','game'],'29T21:00:00Z')
w('deep','These deep-sea creatures are REAL 😱 #shorts',f'No animation. Real cameras filmed these animals, some of them more than two miles under the sea: the bigfin squid, a giant living string, a six-gill shark and the ghost octopus called Casper.\n\nWhich one would scare you most?\n\n{V}\n{N} {M}\n#ocean #deepsea #animals #creatures',['deep sea','ocean','bigfin squid','sea creatures','octopus','real footage','animals'],'30T00:00:00Z')
w('journey','What If You Fell From Space to the Bottom of the Ocean?',f'''You start 250 miles above the Earth, next to the space station. You will not stop until you reach the deepest place on the planet, almost 7 miles under the sea. Most of what you see was filmed by real cameras.

On the way: Hurricane Milton from above, the fire outside a spaceship window, the man who jumped from the edge of space in 1960, a fish that swallows a shark, the bigfin squid, an underwater volcano and the bottom of the Mariana Trench.

Where should we fall next: Jupiter, or a black hole? Tell us in the comments and subscribe.

{A3} {V}
Footage: NASA, NOAA Ocean Exploration and U.S. Air Force (public domain). Photo of the Trieste: U.S. Navy (public domain).
{M}
{TX}

#whatif #space #ocean #science''',['what if','space','ocean','mariana trench','deep sea','science documentary','challenger deep','nasa','sea creatures','free fall'],'29T19:30:00Z')
