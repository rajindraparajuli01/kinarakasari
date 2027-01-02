import json
D='/home/user/blend/clips/sun_'; c=lambda i:[f'{D}{i}.mp4']
S=[dict(text='If the Sun disappeared right now, you would not notice it for eight minutes.',img=c(2),big='THE SUN IS GONE'),
dict(text='Its last light is still on the way. And then, in one second, the day is over.',img=c(0),big='MINUTE 8'),
dict(text='The cities still shine. But the Moon is gone from the sky, too. It only ever reflected the Sun.',img=c(1),big='NO MOONLIGHT'),
dict(text='After one week, the average temperature on Earth is below zero Fahrenheit.',img=c(3),big='WEEK 1: 0 °F'),
dict(text='After one year, it is one hundred below. The last people live where the ground is warm, close to volcanoes.',img=c(4),big='YEAR 1: -100 °F'),
dict(text='Much later, even the air freezes, and it falls down like snow.',img=c(5),big='THE AIR FALLS DOWN'),
dict(text='And the Earth just keeps flying through the dark, at sixty-seven thousand miles an hour.',img=c(6),big='67,000 MPH'),
dict(text='And for the first eight minutes, nobody even knew.',img=c(2))]
for s in S: s['stamp']='3D animation'
json.dump(dict(brand='gilded',label='',scenes=S),open('/home/user/blend/sun.json','w'),indent=1)
