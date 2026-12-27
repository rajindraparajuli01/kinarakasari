# Day 29 (Gilded, Mystery series): Harry Peglar and the lost Franklin expedition (1845), DNA identification published May 2026.
# Sources: CNN (12 May 2026), University of Waterloo via ScienceDaily (2026), Parks Canada, Royal Museums Greenwich, Smithsonian, USNI Naval History.
# No images of remains. Why he wore other clothes is the researchers' and a curator's suggestion, not a proven fact.
import json
ROUTE=[[0,51.5],[-8,59],[-45,59],[-54,69],[-80,74],[-91.9,74.7],[-98.5,69.7]]
def steps(t,*i): return dict(type='steps',title=t,items=[list(x) for x in i])
def vs(a,b,c,d): return dict(type='versus',a=[a,b],b=[c,d])
def cnt(n,l,pre='',suf=''): return dict(type='count',to=n,pre=pre,suf=suf,label=l)
def ls(t,*i): return dict(type='list',title=t,items=list(i))
L=[ # (key, text, big, category, gfx)
('hook',"In 1859, searchers in the Arctic found the remains of a sailor lying alone. His papers said he was Harry Peglar. But his clothes said he was somebody else.","THE WRONG UNIFORM",'arctic',None),
('hook2',"It would take more than a century and a half, and the DNA of living relatives, to find out who he really was. And the answer raised a new question.","WHO WAS HE?",'note',None),
('day',"This is Day 29 of our Mystery series: the sailor in the wrong uniform.","DAY 29",'ships',None),
('start',"The story begins in 1845, when two British ships left England. They were called Erebus and Terror, and their commander was Sir John Franklin, an experienced polar explorer.","SIR JOHN FRANKLIN",'franklin',None),
('goal',"Franklin was looking for the Northwest Passage, a sea route across the top of North America. If it could be sailed, it promised a shorter way between Europe and Asia.",None,'map',dict(type='map',on=['CAN'],box=[-140,46,8,79],pins=[['London',0,51.5],['King William Island',-98.5,69.7]],path=ROUTE)),
('men',"One hundred and twenty nine men sailed into the ice. Not one of them came home.",None,'ships',cnt(129,'men lost')),
('silence',"At first, nobody in Britain was alarmed, because a voyage like this could take years. But the years went by without a word, and search ships were sent, one after another.","NO WORD FROM THE ICE",'arctic',None),
('note',"Then, in 1859, a search party reached a lonely point on King William Island. There they found a single sheet of paper, left by the expedition itself. It carried two messages, written almost a year apart.","THE NOTE",'note',None),
('two',"The first, from May 1847, sounded calm, and said that all was well. The second had been squeezed around the edges in April 1848. By then, everything had changed.",None,'note',vs('MAY 1847','All well','APRIL 1848','Ships abandoned')),
('dead',"Franklin was dead. He had died on the eleventh of June, 1847, only two weeks after that first message. In all, twenty four men had already been lost.",None,'franklin',cnt(24,'already lost by April 1848')),
('walk',"The two ships had been trapped in the ice for nearly two years. So the remaining one hundred and five men abandoned them, and started to walk. They dragged boats on sleds along a frozen coast, hoping to reach safety in the south.","105 MEN WALKED",'ships',None),
('none',"None of them survived the journey. What happened along the way had to be pieced together from whatever they left behind.",None,'arctic',steps('THE LAST VOYAGE',('1845','Two ships leave England'),('1847','Franklin dies'),('1848','The ships are abandoned'))),
('inuit',"There were witnesses, though. Inuit families had seen some of these men, and they passed their accounts down for generations. For a long time, many people in Britain did not listen.","THE INUIT KNEW",'arctic',None),
('wrecks',"They should have. When the ships were finally found, Inuit knowledge had helped lead the way. Erebus was located in 2014, and Terror two years later.",None,'ships',steps('THE SHIPS ARE FOUND',('2014','HMS Erebus'),('2016','HMS Terror'))),
('relics',"On land, searchers had found boats, spoons and buttons scattered along the route, and human remains too. But almost none of those men could be given a name.","NO NAMES",'arctic',None),
('except',"Except, perhaps, one. The lone sailor found in 1859 carried a seaman's certificate that belonged to Harry Peglar. With it were some of the only written papers ever recovered from the expedition.","THE PEGLAR PAPERS",'note',None),
('poem',"They contained poetry, and what seem to be descriptions of events on the journey. So the case looked simple. The man with Peglar's papers must be Peglar.",None,'note',ls('FOUND WITH HIM',"A seaman's certificate","Handwritten papers","Lines of poetry")),
('but',"But something did not fit. Peglar was captain of the foretop on Terror, a petty officer in charge of men who worked the sails. The man on the ground was dressed like a steward, a servant on board.",None,'card',vs('THE PAPERS','A petty officer','THE CLOTHES','A steward')),
('friend',"That small detail opened a big question. Was this really Peglar? Or had Peglar handed his papers to a friend, and asked him to carry them home?","PEGLAR, OR A FRIEND?",'card',None),
('open',"With no way to test either idea, the argument went on for generations. Then science caught up with it.","SCIENCE CATCHES UP",'lab',None),
('team',"A team led by Doctor Douglas Stenton, of the University of Waterloo in Canada, extracted DNA from the remains. Then they searched for living relatives, through unbroken family lines.",None,'tree',steps('HOW THEY TESTED IT',('1','DNA from the remains'),('2','Trace living relatives'),('3','Compare the two'))),
('stew',"They tested the descendants of the stewards who might have been wearing those clothes. None of them was the answer.","NOT A STEWARD",'lab',None),
('match',"The match was Harry Peglar himself. The papers had told the truth all along, and in May 2026 his identification was published.","IT WAS PEGLAR",'note',None),
('why',"But that only sharpens the mystery. If this was Peglar, why was he wearing a steward's clothes?","WHY THE CLOTHES?",'card',None),
('rank',"One possibility is that he had been reduced in rank during the voyage. A curator at Royal Museums Greenwich says that now seems clear, and that his earlier naval record included trouble over his conduct. Still, no document found so far tells us exactly what happened.",None,'card',vs('THE THEORY','Reduced in rank','THE PROOF','No document yet')),
('three',"Peglar was not the only sailor to get his name back. The same team identified three men from Erebus: William Orren, David Young and John Bridgens.",None,'ships',ls('THREE MORE NAMES','William Orren','David Young','John Bridgens')),
('young',"Young had joined the expedition at only seventeen. And Bridgens turned out to be a distant relative of a journalist who works for the BBC today.","A FAMILY LINK",'tree',None),
('six',"That makes six sailors identified by DNA so far. More than a hundred others are still waiting for their names.",None,'lab',cnt(6,'sailors identified by DNA')),
('big',"And the biggest mystery is still there. Why did one hundred and five men leave their ships, and walk into the ice? Hunger, illness and cold have all been suggested, but no single answer has been proven.",None,'arctic',ls('WHY DID THEY LEAVE?','Hunger','Illness','Cold')),
('know',"So here is what we know. Two ships sailed for the Northwest Passage in 1845, and every man on board was lost. In 2026, DNA showed that the sailor in the wrong uniform really was Harry Peglar.","WHAT WE KNOW",'ships',None),
('end',"Why he was dressed that way, and why the ships were abandoned, are still open questions. What do you think happened to Harry Peglar on that last voyage? Tell me in the comments.","STILL OPEN",'arctic',None),
('sub',"And if you like real mysteries told carefully, subscribe for the next case.","SUBSCRIBE",'card',None),
]
def sc(t,b,c,g): return dict(text=t,**({'gfx':g} if g else {'big':b} if b else {}),cat=c)
K={k:sc(*r) for k,*r in L}
def short(hook,*r): return [sc(*hook)]+[K[x] if isinstance(x,str) else sc(*x) for x in r]
E=("The full story is on the channel.","FULL STORY ON THE CHANNEL",'ships',None)
out=dict(long=list(K.values()),
 short1=short(("This sailor died in the wrong uniform. It took more than one hundred and sixty years to prove his name.","THE WRONG UNIFORM",'arctic',None),
   ("In 1859, searchers in the Arctic found his remains, with papers that belonged to Harry Peglar, a petty officer on HMS Terror. But he was dressed like a steward, a servant on board.",None,'card',vs('THE PAPERS','A petty officer','THE CLOTHES','A steward')),
   'friend','match',("So why the steward's clothes? He may have been reduced in rank, but nobody has found the proof.","WHY THE CLOTHES?",'card',None),E),
 short2=short(("One hundred and twenty nine men sailed into the ice. Not one came home.",None,'ships',cnt(129,'men lost')),
   ("In 1845, Sir John Franklin took two British ships to search for the Northwest Passage, a sea route across the top of North America.","1845",'franklin',None),
   'walk',("None of them survived. Why did they leave their ships? Hunger, illness and cold have all been suggested, but nothing has been proven.",None,'arctic',ls('WHY DID THEY LEAVE?','Hunger','Illness','Cold')),E),
 short3=short(("This note said all was well. Within two weeks, the man in command was dead.","ALL WELL",'note',None),
   ("It was left on King William Island by the lost Franklin expedition, and searchers found it in 1859.","THE NOTE",'map',None),
   'two','dead',("The remaining one hundred and five men left their ships and walked into the ice. This one sheet of paper is how the world found out.","105 MEN WALKED",'arctic',None),E))
json.dump(out,open('scripts.json','w'),indent=1)
print({k:(len(v),sum(len(s['text'].split()) for s in v)) for k,v in out.items()})
