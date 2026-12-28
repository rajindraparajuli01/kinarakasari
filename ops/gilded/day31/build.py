# Day 31 (Gilded, Mystery series): Malaysia Airlines Flight MH370, missing since 8 March 2014; the seabed search resumed on 6 December 2026.
# Sources: Al Jazeera/AFP/Reuters (7 Dec 2026), mh370map.com (contract and progress figures, 27 Dec 2026), Malaysian safety report (30 July 2018, via UPI, Irish Times, Euronews), ATSB, Wikipedia.
# Legal care: 239 people died or are missing. Nobody is blamed; no pilot is named or accused; the report could not find the cause. RE-CHECK on production day that the wreck has not been found and update 'now2'.
import json
def steps(t,*i): return dict(type='steps',title=t,items=[list(x) for x in i])
def vs(a,b,c,d): return dict(type='versus',a=[a,b],b=[c,d])
def cnt(n,l,pre='',suf=''): return dict(type='count',to=n,pre=pre,suf=suf,label=l)
def ls(t,*i): return dict(type='list',title=t,items=list(i))
def mp(box,pins,path,*on): return dict(type='map',on=list(on),box=box,pins=pins,path=path)
SEA=mp([94,-1,112,14],[['Kuala Lumpur',101.7,2.75],['Penang',100.3,5.4]],[[101.7,2.75],[103.6,6.9],[100.3,5.4],[96.6,6.6]],'MYS')
ARC=mp([72,-42,122,12],[['Kuala Lumpur',101.7,2.75],['Search area',93.5,-34.5],['Perth',115.9,-31.9]],[[101.7,2.75],[96.6,6.6],[93.5,-6],[93.5,-34.5]],'AUS','MYS')
L=[ # (key, text, big, category, gfx)
('hook',"Somewhere in the southern Indian Ocean, a ship is looking for an airliner that vanished almost thirteen years ago. If it finds nothing, the company that sent it will not be paid at all.","NO FIND, NO FEE",'ship',None),
('hook2',"The plane was a Boeing 777, with two hundred and thirty nine people on board. It is one of the largest things that modern technology has ever lost.",None,'plane',cnt(239,'people on board')),
('day',"This is Day 31 of our Mystery series: the search for Malaysia Airlines Flight 370.","DAY 31",'plane',None),
('go',"It was the eighth of March, 2014. Just after half past midnight, the flight left Kuala Lumpur for Beijing, on a route that it was supposed to finish before breakfast.","8 MARCH 2014",'airport',None),
('radio',"Less than forty minutes later, the cockpit spoke to air traffic control for the last time. The words were completely ordinary: good night, Malaysian three seven zero.","THE LAST WORDS",'cockpit',None),
('trans',"About two minutes after that, the plane disappeared from the controllers' screens. Its transponder, the device that tells radar who you are, had stopped sending. Nobody had called for help.",None,'cockpit',steps('THE LAST CONTACT',('1:19','Last radio call'),('1:21','Gone from the screens'),('','No distress call'))),
('turn',"But the plane had not crashed there. Military radar showed that it had turned around, crossed back over Malaysia, and flown out to the west. The last radar trace came more than an hour later.",None,'cockpit',SEA),
('ping',"After that, only one thing could still hear it. A satellite, high above the Indian Ocean, kept sending the plane a simple electronic question, asking whether it was still there. And the plane kept answering.","THE SATELLITE HEARD IT",'satellite',None),
('arc',"The last signal came at nineteen minutes past eight in the morning, more than seven hours after takeoff. It carried no position. But by studying the signals, engineers worked out that the plane must have flown far to the south.",None,'satellite',cnt(7,'in the air after takeoff',suf='+ hours')),
('arc2',"They drew a long curve across the ocean, now known as the seventh arc. Somewhere close to that line, the fuel must have run out.",None,'sea',ARC),
('search1',"Ships and planes from many countries searched the surface for weeks. Then an underwater search began, led by Australia, in water that is around four kilometres deep.","THE BIGGEST SEARCH IN AVIATION",'search',None),
('blank',"That part of the ocean was so little known that the seabed had to be mapped first. The searchers discovered underwater mountains, and even old shipwrecks. But they did not find the plane.","THEY MAPPED THE SEABED",'sea',None),
('area',"By January 2017, they had covered a hundred and twenty thousand square kilometres. Then the search was suspended.",None,'search',cnt(120000,'searched by January 2017',suf=' km²')),
('flap',"The first real piece of the plane had been found by accident. In July 2015, people on the island of Reunion saw a strange object on the beach. It was part of a wing, and French investigators confirmed that it came from Flight 370.","FOUND ON A BEACH",'beach',None),
('debris',"More pieces were found later, on the coast of Africa and on islands in the Indian Ocean. They had drifted for thousands of kilometres, so they proved that the plane had ended in the sea, but not where.",None,'beach',vs('THE DEBRIS PROVED','It ended in the sea','IT COULD NOT SHOW','Exactly where')),
('oi1',"In 2018, a private company called Ocean Infinity tried a new idea. It sent a group of underwater drones, which could search far more seabed in a day. After several months, it had found nothing either.","THE DRONES GO DOWN",'ship',None),
('rep',"That same year, Malaysia published its safety report. The investigators believed that the plane had been turned by hand, and not by the autopilot. But they were unable to determine the real cause.","CAUSE: UNKNOWN",'file',None),
('rep2',"They could not rule out that somebody else had interfered, and they found nothing to prove who, or why. The leader of the investigation said that only the wreckage could give a final answer.",None,'file',ls('WHAT THE REPORT COULD NOT SAY','Who turned the plane','Why it was turned','Where it is now')),
('atc',"The report did find one clear failure. Controllers in Malaysia and Vietnam had not followed the emergency procedures in time, and precious hours were lost before the search began.","PRECIOUS HOURS LOST",'airport',None),
('theory',"Without the plane, every gap has been filled with a theory. A fire, a failure, a hijacking, a deliberate act. Some are more likely than others, but none of them has been proven, so we will not accuse anybody here.",None,'cockpit',ls('THEORIES, NOT PROOF','Fire or failure','Hijacking','A deliberate act')),
('box',"The answers may be inside two metal boxes. One recorded the flight data, and the other recorded the sounds of the cockpit. They have been lying in the dark since 2014.","THE BLACK BOXES",'lab',None),
('boxcatch',"But there is a catch. The cockpit recorder keeps only the last two hours of sound, so the moment when the plane turned back may have been recorded over.",None,'lab',vs('MAY BE SAVED','The last two hours','MAY BE LOST','The moment it turned')),
('deal',"In March 2025, Malaysia signed a new agreement with Ocean Infinity. The company would search fifteen thousand square kilometres of new seabed, and be paid seventy million dollars, but only if it found the plane.",None,'ship',cnt(70,'only if the plane is found',pre='$',suf=' million')),
('half',"By early 2026 it had searched about half of that area, and found nothing. Then the southern winter came, the sea became too rough, and the ship had to wait.",None,'sea',dict(type='bars',title='THE NEW SEARCH AREA',items=[['Searched',7571,'7,571 km²'],['Still to search',7429,'7,429 km²']])),
('now',"On the sixth of December, 2026, the search began again. Malaysia says that it will last sixty days in total, in the area with the highest chance of finding the aircraft.","THE SEARCH IS BACK ON",'ship',None),
('now2',"As this video was made, at the end of December, nothing had been announced. But there is still seabed that nobody has ever looked at, and the contract runs until June 2027.",None,'sea',steps('THIS SEASON',('6 DEC','Search begins again'),('60 DAYS','Planned in total'),('JUNE 2027','The contract ends'))),
('fam',"For the families, this is not a puzzle. In a message this month, they said they were hopeful that the new search would bring them closer to the answers they have all been waiting for.","THE FAMILIES ARE STILL WAITING",'sea',None),
('know',"So here is what we know. The plane turned back, flew on for hours, and ended somewhere in the southern Indian Ocean. Nobody knows why, and nobody knows exactly where.","WHAT WE KNOW",'plane',None),
('end',"Perhaps the answer is lying in the half that is still left. Do you think they will find it this time? Tell me in the comments.","WILL THEY FIND IT?",'ship',None),
('sub',"And if you like real mysteries told carefully, subscribe for the next case.","SUBSCRIBE",'plane',None),
]
def sc(t,b,c,g): return dict(text=t,**({'gfx':g} if g else {'big':b} if b else {}),cat=c)
K={k:sc(*r) for k,*r in L}
def short(hook,*r): return [sc(*hook)]+[K[x] if isinstance(x,str) else sc(*x) for x in r]
E=("The full story is on the channel.","FULL STORY ON THE CHANNEL",'plane',None)
out=dict(long=list(K.values()),
 short1=short(("If this ship finds nothing, nobody gets paid. If it finds the plane, it earns seventy million dollars.",None,'ship',cnt(70,'only if the plane is found',pre='$',suf=' million')),
   ("It is looking for Flight MH370, which vanished in 2014 with two hundred and thirty nine people on board.","FLIGHT MH370",'plane',None),
   'half',("On the sixth of December, 2026, the search began again. Malaysia says that it will last sixty days in total.","THE SEARCH IS BACK ON",'ship',None),
   ("Do you think they will find it this time?","WILL THEY FIND IT?",'sea',None),E),
 short2=short(("This plane vanished from radar. But for hours, a satellite could still hear it.","IT WAS STILL FLYING",'satellite',None),
   ("Flight MH370 left Kuala Lumpur in March 2014. About forty minutes later it was gone from the controllers' screens, and nobody had called for help.","8 MARCH 2014",'plane',None),
   ("But the plane was still answering a satellite, again and again, until nineteen minutes past eight in the morning.",None,'satellite',steps('THE LAST SIGNALS',('1:21','Gone from the screens'),('2:22','Last radar trace'),('8:19','Last satellite signal'))),
   'arc2',("It has never been found.","NEVER FOUND",'sea',None),E),
 short3=short(("A piece of a missing airliner washed up on a beach, thousands of kilometres away.","FOUND ON A BEACH",'beach',None),
   ("It was July 2015, on the island of Reunion. Flight MH370 had been missing for more than a year, and the search had found nothing.","JULY 2015",'sea',None),
   ("It was part of a wing, and French investigators confirmed where it came from. The plane really had ended in the ocean.","IT WAS FROM MH370",'plane',None),
   'debris',("The rest of the plane is still missing. A new search is under way right now.","STILL MISSING",'ship',None),E))
json.dump(out,open('scripts.json','w'),indent=1,ensure_ascii=False)
print({k:(len(v),sum(len(s['text'].split()) for s in v)) for k,v in out.items()})
