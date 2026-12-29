import json
D='/home/user/blend/clips/worlds_'; c=lambda i:[f'{D}{i}.mp4']
S=[dict(text='If you jump here, you will never come down again.',img=c(0),big='ONE JUMP. GOODBYE.'),
dict(text='At home, a good jump lifts you about one and a half feet.',img=c(1),big='EARTH: 1.5 FEET'),
dict(text='With the same push on Mars, you go more than four feet up.',img=c(2),big='MARS: 4 FEET'),
dict(text='On the Moon, ten feet. That is as high as a basketball hoop, and you hang in the air for almost four seconds.',img=c(3),big='MOON: 10 FEET'),
dict(text='On Pluto, about twenty-five feet. You could land on the roof of a house.',img=c(4),big='PLUTO: 25 FEET'),
dict(text="This is Enceladus, a small moon of Saturn. Here you fly one hundred and forty feet up, and it takes almost a minute to come back.",img=c(5),big='ENCELADUS: 140 FEET'),
dict(text='And this is a comet, only about two and a half miles wide. Its gravity is so weak that your jump is faster than it can hold. You simply leave. Forever.',img=c(6),big='COMET: NO WAY BACK'),
dict(text='So, where would you jump first?',img=c(3))]
for s in S: s['stamp']='3D animation'
json.dump(dict(brand='gilded',label='',scenes=S),open('/home/user/blend/jump.json','w'),indent=1)
