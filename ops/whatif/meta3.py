# 31 Dec: titles, descriptions, times
exec(open('/home/user/blend/meta2.py').read().split("def w(")[0])
O='Footage: NOAA Ocean Exploration (public domain).'; AI='A few scenes are AI-generated video, marked on screen.'
def w(n,title,d,tags,at):
    assert len(title)<(100 if n=='sunlong' else 60) and len(d.encode())<5000,n; json.dump(dict(title=title,description=d,tags=tags,categoryId='27',lang='en',publishAt=at,thumbnail=f'/home/user/blend/{n}_'+('thumb' if n=='sunlong' else 'cover')+'.jpg'),open(f'{n}_yt.json','w'),indent=1)
w('sun','What if the Sun disappeared right now? 🌑 #Shorts',f'For eight minutes, nobody would know. Then the light goes out, and the Earth flies away in a straight line.\n\nWhere would you go to stay alive?\n\n(The temperatures are estimates by scientists.)\n\n{A3} {V}\n{M}\n{TX}\n#whatif #sun #space #science',['what if','sun','what if the sun disappeared','earth','space','science','planets'],'2026-12-31T15:00:00Z')
w('ecl','Real camera: the Sun goes out at 50,000 feet #Shorts',f'This is not animation. On August 12, 2026, a NASA WB-57 jet raced the shadow of the Moon from Iceland.\n\nWould you take the seat behind the pilot?\n\n{V}\n{S} {M}\n#eclipse #nasa #space #aviation',['eclipse','total solar eclipse','nasa','wb-57','jet','space','sun','real footage'],'2026-12-31T18:00:00Z')
w('night','Guess the country by its night lights 🌃 #Shorts',f'Five countries, only their lights at night. The last one is a trap. How many did you get? Write your score in the comments.\n\n{V}\nNight lights: NASA Black Marble (public domain). {M}\n#guess #geography #quiz #space',['guess the country','geography quiz','earth at night','quiz','countries','nasa','game'],'2026-12-31T21:00:00Z')
w('deep2','These deep-sea creatures are REAL (part 2) 🐙 #Shorts',f'A fish that looks like a pizza, a flower that is not a flower, and a mother who does not leave her eggs for years.\n\nWhich one would you not want to meet in the dark?\n\n{V}\n{O} {M}\n#ocean #deepsea #animals #nature',['deep sea','ocean','sea creatures','octopus','dragonfish','batfish','real footage','animals'],'2027-01-01T00:00:00Z')
w('sunlong','What If the Sun Disappeared? Minute by Minute Until the Air Freezes',f'''The Sun is gone, and for eight minutes nobody knows. Then the light goes out, the Earth leaves its orbit, the seas get a lid of ice, and one day the air itself falls from the sky.

We follow the Earth from the first minute to the last: who can survive, why the trees wait, why you would not run out of oxygen, and why some creatures at the bottom of the sea would not even notice.

This cannot really happen: stars do not vanish. The temperatures and times are estimates by scientists, and they do not agree on all of them. The pictures of the Sun, the 2026 eclipse, the ice, the hurricane and the deep sea are real.

The light goes out tonight and you can take three things to Iceland. What do you take? Tell us in the comments and subscribe.

{A3} {AI} {V}
Footage: NASA, NOAA Ocean Exploration (public domain).
{M}
{TX}

#whatif #sun #space #science''',['what if','what if the sun disappeared','sun','space','earth','science documentary','rogue planet','survival','nasa'],'2026-12-31T19:30:00Z')
