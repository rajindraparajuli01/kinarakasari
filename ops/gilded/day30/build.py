# Day 30 (Gilded, Mystery series): Amelia Earhart, missing since 2 July 1937; the "Taraia Object" was ruled out in October 2026.
# Sources: Purdue University newsroom and AVweb (19 Oct 2026), Wikipedia (Amelia Earhart; Speculation on the disappearance), USCGC Itasca radio log.
# Balance: ditching at sea is the most widely accepted explanation; Nikumaroro is a hypothesis. No images of remains. Theories of capture are called unproven.
import json
def steps(t,*i): return dict(type='steps',title=t,items=[list(x) for x in i])
def vs(a,b,c,d): return dict(type='versus',a=[a,b],b=[c,d])
def cnt(n,l,pre='',suf=''): return dict(type='count',to=n,pre=pre,suf=suf,label=l)
def ls(t,*i): return dict(type='list',title=t,items=list(i))
L=[ # (key, text, big, category, gfx)
('hook',"In October 2026, a team landed on a remote Pacific island to check a strange shape in a satellite picture. They hoped it was the most famous missing plane in the world.","THE SHAPE IN THE LAGOON",'island',None),
('hook2',"It belonged, they thought, to Amelia Earhart, who vanished in 1937. What they found ended one theory. But it did not end the mystery.","WHERE IS AMELIA EARHART?",'amelia',None),
('day',"This is Day 30 of our Mystery series: the last flight of Amelia Earhart.","DAY 30",'plane',None),
('who',"By 1937, Earhart was one of the most famous pilots alive. Five years earlier, she had become the first woman to fly alone, without stopping, across the Atlantic Ocean.","FIRST WOMAN ACROSS, ALONE",'amelia',None),
('plan',"Now she wanted something even bigger, a flight around the world. Her plane was a twin engined Lockheed Electra, and her navigator was Fred Noonan.",None,'plane',ls('THE LAST FLIGHT','Pilot: Amelia Earhart','Navigator: Fred Noonan','Plane: Lockheed Electra')),
('far',"They left Miami on the first of June, and flew east across South America, Africa and Asia. By the end of the month they had reached Lae, in New Guinea, with about twenty two thousand miles behind them.",None,'plane',cnt(22000,'miles already flown')),
('leg',"Only the Pacific was left, and the next stop was the hardest. Howland Island is a flat strip of land, barely more than a mile long, and more than two and a half thousand miles from Lae.",None,'ocean',steps('THE HARDEST LEG',('1','Take off from Lae'),('2','2,556 miles of ocean'),('3','Find one tiny island'))),
('go',"They took off on the second of July, heavily loaded with fuel, for a flight of about twenty hours. At Howland, a Coast Guard ship called the Itasca was waiting to guide them in.","2 JULY 1937",'itasca',None),
('radio',"As morning came, the ship could hear Earhart's voice, strong and clear. But she could not hear the ship. Each side was calling, and only one of them was getting through.",None,'phone',vs('THE SHIP','Could hear her','EARHART','Could not hear the ship')),
('gas',"Then came a message that everyone on board remembered. She said that they must be close, but could not see the ship, and that gas was running low.","GAS IS RUNNING LOW",'itasca',None),
('last',"About an hour later, she reported that they were flying along a line, running north and south. Then the radio went quiet. It was the last message the ship ever received from her.","THE LAST MESSAGE",'ocean',None),
('search',"The Navy and the Coast Guard searched the ocean for more than two weeks. It cost four million dollars, and it was the most expensive search in American history up to that time.",None,'ocean',cnt(4,'the cost of the search in 1937',pre='$',suf=' million')),
('nil',"They found nothing. No wreckage, no life raft, and no sign of Earhart or Noonan. In January 1939, she was officially declared dead.","NOTHING WAS FOUND",'ocean',None),
('sea',"The Navy's conclusion was simple. The plane had run out of fuel, and come down in the sea near Howland. It is still the explanation that most historians accept.","THE SIMPLEST ANSWER",'file',None),
('butline',"But that last message left a door open. If she was flying along a line to the south, it might have led her to another island, about four hundred miles away.","ANOTHER ISLAND?",'island',None),
('niku',"Today it is called Nikumaroro. It has a wide, flat reef, and some researchers believe that the Electra could have landed there, leaving Earhart and Noonan as castaways.",None,'island',vs('THEORY ONE','Lost at sea','THEORY TWO','Castaways')),
('bones',"In 1940, a British officer reported that human bones had been found on that island, along with part of a shoe and a box for a navigation instrument. He wondered if they could be hers.","1940",'file',None),
('doc',"A doctor in Fiji measured the bones, and decided that they came from a man. Then the bones were lost. In 2018, an anthropologist studied his old measurements again, and argued that they fitted Earhart after all.",None,'finger',steps('THE LOST BONES',('1940','Found on the island'),('1941','A doctor says: a man'),('2018','A new study disagrees'))),
('crit',"Other experts were not convinced. The study had only seven old measurements to work with, and the box was later linked to a survey team. Without the bones, nobody can test their DNA.","NO BONES, NO DNA",'lab',None),
('deep',"Meanwhile, others kept looking at sea. Deep sea teams have scanned the ocean floor around Howland Island again and again, with sonar. None of them has found her plane.","THE DEEP SEARCH",'ocean',None),
('shape',"Then, in 2020, somebody noticed a shape in a satellite picture of Nikumaroro. It was long, it was bright, and it was lying in the lagoon. It became known as the Taraia Object.","THE TARAIA OBJECT",'island',None),
('purdue',"One university had a special reason to care. Purdue, in Indiana, had once employed Earhart and helped to pay for her plane. So it backed an expedition to go and look.",None,'amelia',ls('THE 2026 EXPEDITION','17 team members','7 days near the island','4 days on shore')),
('storm',"Bad weather kept interrupting the work. But when the team finally reached the place, there was no metal. There was wood.","NO METAL",'island',None),
('trees',"The object was most likely a group of large trees, washed up on a bank of sand. The bright surface that had looked like metal was a natural mineral coating.",None,'beach',vs('FROM SPACE','It looked like metal','ON THE GROUND','Trees')),
('quote',"The leader of the expedition, Rick Pettigrew, did not call it a failure. He said that the hypothesis had been tested, and that the results were in.","\"THE RESULTS ARE IN\"",'file',None),
('sci',"And that is how a mystery like this gets smaller. One idea is checked, and crossed off the list. Purdue says that it is still committed to the search.",None,'island',ls('STILL NOT FOUND','The plane','Amelia Earhart','Fred Noonan')),
('theo',"There are other stories too, such as the claim that she was captured, or that she came home under another name. No solid evidence has ever been found for them.","STORIES WITHOUT PROOF",'file',None),
('know',"So here is what we know. On the second of July, 1937, Earhart and Noonan came close enough for a ship to hear them clearly. Then they disappeared, and nobody has ever found their plane.","WHAT WE KNOW",'plane',None),
('end',"Perhaps it is lying deep in the ocean near Howland Island. Perhaps it reached another shore. Which do you think it was, the sea or the island? Tell me in the comments.","THE SEA, OR THE ISLAND?",'ocean',None),
('sub',"And if you like real mysteries told carefully, subscribe for the next case.","SUBSCRIBE",'amelia',None),
]
def sc(t,b,c,g): return dict(text=t,**({'gfx':g} if g else {'big':b} if b else {}),cat=c)
K={k:sc(*r) for k,*r in L}
def short(hook,*r): return [sc(*hook)]+[K[x] if isinstance(x,str) else sc(*x) for x in r]
E=("The full story is on the channel.","FULL STORY ON THE CHANNEL",'plane',None)
out=dict(long=list(K.values()),
 short1=short(("They thought this was Amelia Earhart's plane. Then they went to look.","IS THIS HER PLANE?",'island',None),
   ("In 2020, somebody noticed a long, bright shape in a satellite picture of a Pacific island. Earhart had vanished over that ocean in 1937.","THE TARAIA OBJECT",'amelia',None),
   ("In October 2026, a team backed by Purdue University finally reached it. There was no metal. There was wood.",None,'island',ls('THE 2026 EXPEDITION','17 team members','7 days near the island','4 days on shore')),
   'trees',("One theory is crossed off the list. Her plane is still missing.","STILL MISSING",'plane',None),E),
 short2=short(("The ship could hear Amelia Earhart. She could not hear the ship.",None,'phone',vs('THE SHIP','Could hear her','EARHART','Could not hear the ship')),
   ("It was the second of July, 1937. She was looking for a tiny island in the Pacific, on a flight around the world, and a Coast Guard ship was waiting to guide her in.","2 JULY 1937",'itasca',None),
   'gas','last',("Her plane has never been found. Do you think it went down at sea, or reached another island?","SEA OR ISLAND?",'ocean',None),E),
 short3=short(("Bones were found on a desert island in 1940. Were they Amelia Earhart's?","1940",'island',None),
   ("A British officer reported them, along with part of a shoe and a box for a navigation instrument. Earhart had disappeared over the Pacific three years earlier.","THE OFFICER'S REPORT",'file',None),
   'doc','crit',("So the best clue in the case may be the one that somebody lost.","THE LOST CLUE",'amelia',None),E))
json.dump(out,open('scripts.json','w'),indent=1)
print({k:(len(v),sum(len(s['text'].split()) for s in v)) for k,v in out.items()})
