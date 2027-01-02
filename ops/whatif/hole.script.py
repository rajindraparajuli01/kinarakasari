import json
W='/home/user/blend/clips/'; X=[
("Jump into a hole through the whole Earth, and you would never hit the bottom.","A HOLE THROUGH EARTH"),
("Gravity keeps pulling you down, faster and faster, past glowing hot rock.",None),
("Near the center, you are moving at almost eighteen thousand miles an hour.","18,000 MPH"),
("But right at the center, the Earth pulls you equally from every side. Nothing stops you, so you shoot straight past.","ZERO GRAVITY"),
("Now gravity slows you down. After thirty-eight minutes, you reach the other side, and stop for just a moment.","38 MINUTES"),
("Grab the edge, or you fall all the way back. With no air to slow you, that would go on forever.",None),
("Of course, the real core is about as hot as the surface of the Sun. So, would you still jump?","HOT AS THE SUN")]
json.dump(dict(brand='gilded',label='',scenes=[dict(text=t,img=[f'{W}hole_{i}.mp4'],stamp='3D animation',**({'big':b} if b else {})) for i,(t,b) in enumerate(X)]),open('/home/user/blend/hole.json','w'),indent=1)
