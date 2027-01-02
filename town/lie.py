"""cinema look, one complete story: in this town every lie comes true at midnight"""
TITLE='lie';NEW=1;CINE=1
LINES=[('K',"In this town, every lie comes true at midnight.",.36,1.),
('K',"My teacher once said: I have eyes in the back of my head!",.36,1.),
('K',"Well. Now it is true.",.44,1.),
('K',"Greg said that a giant duck ate his homework.",.36,1.),
('K',"So at midnight, the duck came. It ate his homework. And his desk. And his bike!",.40,1.),
('G',"And I told everybody that I have a girlfriend!",.40,1.),
('T',"Greg! Why did you not text me back?",.50,1.),
('K',"So you never say something stupid at eleven fifty nine. Never.",.50,.97),
('K',"But one night, my little sister Lily broke my new phone.",.40,1.),
('L',"I am so sorry! I only wanted to play!",.44,1.),
('K',"I was so angry. I did not think. I just screamed.",.36,1.),
('K',"You are not my sister! You are a chicken!",.70,1.),
('K',"And then I saw the clock.",.70,.95),
('K',"Midnight. And my sister was a chicken.",.60,.97),
('K',"Mom! Mom! This chicken is Lily!",.36,1.),
('M',"Captain, no more lies! But what a nice chicken. Perfect for my soup!",.44,1.),
('K',"Soup? No, no, no!",.36,1.),
('K',"I grabbed my sister, and we ran. And mom was right behind us. With the biggest pot in town.",.40,1.),
('K',"We hid in a bus. We hid in school. But a chicken can never be quiet.",.56,1.),
('K',"And she still stole my fries. She was still too loud. And she still wanted to hold my hand.",.56,1.),
('K',"She was still Lily. And I had told her that she is not my sister.",.70,.96),
('F',"Boy. Only a new lie can beat an old lie.",.60,1.),
('K',"A new lie? Wait. If I say that she is not a chicken, that is a lie!",.44,1.),
('K',"Eleven fifty nine. I ran to the town square. But mom was faster.",.40,1.),
('M',"Got you! Into the pot!",.36,1.),
('K',"Stop! She is not a chicken! She is my sister! The best sister in the world!",.40,1.),
('G',"Do not cook her! Cook me! I am the chicken!",.50,1.),
('K',"And then, it was midnight.",.90,.95),
('L',"Captain? Why am I sitting in a pot?",.70,1.),
('L',"Did you mean it? That I am not your sister?",.70,.97),
('K',"No. That was the worst lie of my life.",.80,.96),
('K',"Mom cried. Lily laughed. And everything was fine. Okay. Almost everything.",.44,1.),
('G',"Bro. I think I laid an egg.",.80,1.),
('K',"In your world, lies do not come true at midnight. But somebody still believes them. So who do you have to say sorry to?",.90,.95)]
EMO={0:'plain',1:'fun',2:'low',3:'fun',4:'hype',5:'laugh',6:'angry',7:'low',8:'plain',9:'sad',10:'angry',11:'shout',12:'low',13:'low',14:'shout',15:'fun',16:'scared',17:'hype',18:'fun',19:'warm',20:'sad',21:'low',22:'hype',23:'hype',24:'shout',25:'shout',26:'shout',27:'low',28:'plain',29:'sad',30:'warm',31:'warm',32:'plain',33:'warm'}
MUSIC=[(0,'fun'),(2,'dark'),(3,'fun'),(7,'dark'),(8,'fun'),(10,'dark'),(14,'fun'),(16,'chase'),(18,'fun'),(20,'sad'),(21,'dark'),(23,'chase'),(27,'dark'),(29,'sad'),(30,'warm'),(32,'fun'),(33,'warm')]
FX=[(0,4,-.05,'pop',.7),(0,8,-.05,'dong',1.),(1,6,-.05,'boing',.6),(2,1,-.05,'creak',.8),(2,4,-.05,'sting',.8),(3,5,-.05,'quack',1.),(4,2,-.05,'dong',.6),(4,4,-.05,'gstep',1.),(4,8,-.05,'crash',.5),(4,11,-.05,'crash',.6),(4,14,-.05,'quack',1.1),(5,7,-.05,'shimmer',.6),(6,0,-.20,'hit',1.),(6,4,-.05,'buzz',.7),(7,2,-.05,'tick',.9),(7,7,-.05,'tick',1.),(7,10,-.05,'hit',.6),(8,6,-.05,'pop',.5),(8,7,-.05,'crash',1.),(10,2,-.05,'riser',.5),(11,0,-.08,'hit',.9),(11,8,-.05,'freeze',.8),(12,5,-.05,'tick',1.1),(13,0,-.10,'dong',1.2),(13,6,-.05,'poof',1.2),(14,0,-.05,'whoosh',.6),(15,8,-.05,'ding',.6),(15,12,-.05,'womp',.6),(17,1,-.05,'whoosh',.8),(17,8,-.05,'gstep',.8),(17,15,-.05,'hit',.8),(18,4,-.05,'horn',.5),(18,8,-.05,'ding',.6),(18,15,.10,'bok',.9),(19,3,-.05,'pop',.9),(19,10,-.05,'bok',.8),(19,16,-.05,'shimmer',.7),(20,8,-.05,'fade',.8),(21,2,-.05,'sting',.5),(22,3,-.05,'scratch',.6),(22,16,-.05,'ding',1.),(23,0,-.05,'tick',1.),(23,4,-.05,'whoosh',.8),(23,10,-.05,'hit',.9),(24,2,-.05,'crash',.5),(25,0,-.08,'hit',1.),(25,10,-.05,'riser',.5),(26,0,-.05,'whoosh',.7),(26,8,-.05,'boing',.7),(27,4,-.05,'dong',1.3),(28,0,-.30,'poof',1.),(28,7,-.05,'pop',.5),(29,1,-.05,'heart',1.),(30,0,-.05,'heart',1.),(30,8,-.05,'shimmer',.8),(31,2,-.05,'pop',.6),(31,9,-.05,'scratch',.6),(32,0,-.35,'bok',.8),(32,6,-.05,'pop',1.),(33,9,-.05,'fade',.7),(33,13,-.05,'heart',1.),(33,22,-.05,'shimmer',.9)]
COL={}
DUCK=('fries_',(1.05,-.62,.0),-.4,1.)
