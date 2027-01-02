"""cinema look, one complete story: in this world a number shows how many times you will see a person again"""
TITLE='meet';NEW=1;CINE=1
LINES=[('K',"In this world, a number shows how many times you will see someone again.",.36,1.),
('K',"My mom? Ten thousand. My teacher? Nine hundred. Way too many!",.36,1.),
('K',"The guy from the pizza shop? Twenty thousand. Okay, I have a problem.",.36,1.),
('K',"And Greg? My best friend? He always had the biggest number in town.",.36,1.),
('G',"Bro, you will never get rid of me!",.50,1.),
('K',"But one morning, I looked at Greg. And his number was one.",.56,.97),
('K',"One. I would see him one more time. And then, never again.",.50,.96),
('G',"Bro, why do you look at me like that?",.40,1.),
('K',"So I did the only smart thing. I closed my eyes, and I ran.",.36,1.),
('K',"Because if I never see him, the one can never become a zero. Right?",.40,1.),
('K',"I hid in a trash can. I hid behind a duck. I went to school as a plant.",.40,1.),
('K',"Greg knocked on my door. Every single day. For sixty seven days.",.44,1.),
('G',"Bro? Did I do something wrong?",.70,.95),
('K',"And then I met old Finn. He had a photo of a boy. Bob. His best friend.",.50,1.),
('F',"His number was one. So I hid from him. That was fifty years ago.",.56,1.),
('K',"Fifty years? And what is his number now?",.50,1.),
('F',"Still one. I saved the number. But I lost my friend.",.80,1.),
('M',"Captain! Greg is moving away! Today!",.36,1.),
('K',"So I ran. Faster than ever. But the truck was already driving.",.40,1.),
('K',"Greg! Greg! Stop!",.40,1.),
('K',"The truck stopped. He got out. And the one started to blink.",.50,.97),
('K',"One goodbye, and it is zero. Forever.",.56,.95),
('K',"But then I understood. The number only counts how many times we meet. It does not say how long!",.44,1.),
('K',"So I hugged him. And I did not let go.",.56,.97),
('G',"Bro. You have to let go now.",.36,1.),
('K',"No.",.50,.95),
('K',"One hour. One night. One week!",.40,1.),
('M',"Okay, fine! He can live with us!",.50,1.),
('K',"That was three years ago. And it is still the same meeting. He sleeps in my room. He eats my pizza. He even waits outside the toilet.",.44,1.),
('G',"Bro, are you done?",.56,1.),
('K',"And old Finn? He took the bus. And he knocked on a door.",.60,.96),
('B',"You are late, Finn.",.80,.95),
('K',"In your world, nobody can see the number. So if somebody had a one today, who would you hug?",.90,.95)]
EMO={0:'plain',1:'fun',2:'fun',3:'fun',4:'hype',5:'low',6:'sad',7:'fun',8:'hype',9:'fun',10:'fun',11:'plain',12:'sad',13:'low',14:'low',15:'scared',16:'sad',17:'shout',18:'hype',19:'shout',20:'low',21:'sad',22:'hype',23:'warm',24:'fun',25:'angry',26:'hype',27:'shout',28:'fun',29:'fun',30:'warm',31:'warm',32:'warm'}
MUSIC=[(0,'fun'),(5,'dark'),(7,'fun'),(12,'sad'),(13,'dark'),(16,'sad'),(17,'chase'),(20,'dark'),(21,'sad'),(22,'chase'),(23,'warm'),(24,'fun'),(30,'warm')]
FX=[(0,5,-.05,'ding',.8),(0,8,-.05,'pop',.8),(1,2,-.05,'ding',.8),(1,6,-.05,'womp',.5),(2,6,-.05,'ding',.8),(2,8,-.05,'boing',.6),(3,7,-.05,'riser',.4),(3,10,-.05,'hit',.8),(4,4,-.05,'pop',.7),(5,7,-.05,'powerd',.9),(5,11,-.05,'freeze',1.),(6,0,-.05,'heart',1.1),(6,4,-.05,'heart',.9),(6,10,-.05,'fade',.9),(7,0,-.05,'boing',.6),(8,7,-.05,'whoosh',.7),(8,13,.12,'hit',1.1),(9,1,-.05,'scratch',.5),(9,13,-.05,'ding',1.),(10,1,-.05,'crash',.5),(10,9,-.05,'quack',1.1),(10,16,-.05,'womp',.5),(11,1,-.05,'knock',1.1),(11,5,-.05,'tick',.9),(11,9,-.05,'ding',.9),(12,0,-.40,'knock',.7),(13,8,-.05,'swish',.7),(13,12,-.05,'shimmer',.6),(14,3,-.05,'heart',1.),(14,9,-.05,'riser',.5),(14,11,-.05,'dong',.7),(16,1,-.05,'hit',.8),(16,8,-.05,'fade',.8),(17,0,-.05,'whoosh',.7),(17,3,-.05,'hit',.9),(18,2,-.05,'whoosh',.8),(18,8,-.05,'horn',.7),(19,0,-.05,'heart',1.),(20,2,-.05,'creak',1.),(20,5,-.05,'hit',.5),(20,10,-.05,'alarm',.5),(21,4,-.05,'powerd',.9),(21,6,-.05,'heart',1.1),(22,2,-.05,'ding',1.),(22,13,-.05,'riser',.5),(22,18,-.05,'shimmer',1.),(23,2,-.05,'hit',.6),(23,2,.10,'shimmer',.8),(24,0,-.05,'boing',.5),(25,0,-.08,'hit',.9),(26,1,-.05,'tick',1.),(26,3,-.05,'tick',1.),(26,5,-.05,'quack',.9),(27,0,-.05,'hit',.7),(28,2,-.05,'whoosh',.7),(28,12,-.05,'boing',.6),(28,17,-.05,'pop',.9),(28,21,-.05,'creak',.7),(29,0,-.35,'knock',.9),(29,3,.35,'flush',.9),(30,3,-.05,'horn',.4),(30,8,-.05,'knock',1.1),(31,0,-.45,'creak',.9),(31,0,-.05,'heart',.9),(32,6,-.05,'fade',.8),(32,13,-.05,'heart',1.),(32,18,-.05,'shimmer',.9)]
COL={}
DUCK=('gout',(1.35,-1.2,.02),-.4,1.)
