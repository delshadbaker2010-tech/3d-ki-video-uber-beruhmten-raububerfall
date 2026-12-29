"""new world, story 5: two beds"""
TITLE='beds';NEW=1
LINES=[('K',"In this town, one person disappears every night. And in the morning, nobody remembers them.",.34,1.),
('K',"We only find empty shoes.",.34,.95),
('K',"I live alone with my mom. Just us two.",.30,1.),
('K',"So why are there two beds in my room?",.40,.95),
('K',"Why does mom always cook for three? Why are there two names on the wall?",.34,1.),
('K',"Captain. And Lily.",.45,.92),
('K',"Mom? Who is Lily?",.40,.95),
('M',"I don't know any Lily.",.24,.92),
('K',"But she was crying. And she didn't know why.",.40,.94),
('K',"Then I looked under the second bed. And I found a note.",.30,1.),
('K',"Find her. Midnight. Lighthouse.",.36,.92),
('K',"It was my own handwriting. Bro, what?",.50,.92),
('K',"So at midnight, I followed the music.",.34,1.),
('K',"The whole town was asleep. But one man was walking. With his eyes closed.",.34,1.),
('K',"Straight into the lighthouse.",.36,.95),
('K',"And inside, there they were. Everybody we forgot.",.45,.95),
('T',"You came back! You promised!",.36,1.),
('K',"Lily. My little sister.",.45,.88),
('T',"You find me every night. And every morning, you forget.",.45,.95),
('K',"Not this time. I took her hand. And we ran!",.30,1.),
('K',"The light was behind us. Faster! Faster!",.30,1.),
('K',"And then, the sun came up.",.50,.95),
('K',"This morning, mom hugged us both. She cried again. But now, she knew why.",.50,.95),
('K',"But there is a third bed in our room now.",.50,.92),
('K',"And nobody knows whose it is.",.60,.90)]
MUSIC=[(0,'dark'),(6,'sad'),(9,'dark'),(16,'sad'),(19,'chase'),(21,'warm'),(23,'dark')]
FX=[(0,5,.0,'whoosh',.7),(0,8,.1,'freeze',.7),(1,3,.0,'poof',.6),(3,4,-.1,'creak',.8),(3,7,.0,'sting',.8),(4,3,.0,'pop',.5),(4,7,.0,'ding',.5),(5,2,-.05,'freeze',1.),(7,0,-.1,'heart',1.),(9,3,.0,'creak',.9),(9,10,.0,'shimmer',.5),(10,0,.0,'hit',.6),(10,2,.0,'dong',.9),(11,4,-.05,'freeze',1.2),(12,2,.0,'dong',1.),(13,0,-.1,'waves',1.),(13,6,.0,'stepf',1.2),(13,8,.0,'stepf',1.2),(13,9,.2,'stepf',1.2),(14,0,.0,'creak',1.),(15,2,-.1,'creak',1.),(15,6,.0,'freeze',.9),(16,0,-.05,'pop',.6),(17,0,-.1,'shimmer',.8),(19,0,-.05,'hit',1.1),(19,7,.0,'alarm',.9),(20,0,.0,'riser',1.),(20,2,.0,'horn',.8),(21,3,-.2,'shimmer',1.),(21,5,.0,'caw',.3),(22,2,.0,'heart',.8),(23,0,-.1,'scratch',.7),(23,5,-.05,'creak',1.),(23,6,.0,'freeze',1.3),(24,0,.0,'heart',1.4),(24,5,.2,'click',1.4)]
EMO={0:'low',1:'low',2:'plain',3:'scared',4:'plain',5:'low',6:'plain',7:'sad',8:'sad',9:'scared',10:'low',11:'low',12:'low',13:'scared',14:'low',15:'low',16:'hype',17:'cry',18:'sad',19:'hype',20:'shout',21:'warm',22:'warm',23:'low',24:'low'}
DUCK=('sneak',(-3.8,3.0,.08),.7,1.6)
