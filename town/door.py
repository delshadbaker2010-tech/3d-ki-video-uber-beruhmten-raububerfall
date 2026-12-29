"""new world, story 2: never open the door after dark"""
TITLE='door';NEW=1
LINES=[('K',"In this town, you never open the door after dark.",.24,1.),
('K',"Not for a friend. Not even for family. Because something out there can copy voices.",.32,1.),
('K',"Last week, Greg opened for free pizza. We are still looking for Greg.",.36,1.),
('K',"Last night, I was home with my mom. And then, somebody knocked.",.95,1.),
('N',"Captain? It's mom. Open the door. It's cold.",.40,.95),
('K',"I froze. Because my mom was standing right behind me.",.36,1.),
('M',"Sweetheart? Who is at the door?",.40,.92),
('K',"Two moms. One voice. I was so cooked.",.34,.95),
('N',"Don't listen to her! I only went out to get the mail!",.22,1.),
('M',"She is lying. Come to me, sweetheart.",.36,.92),
('K',"And at midnight, the door locks forever. We had one minute.",.32,1.),
('K',"So I asked something only my real mom could know.",.22,1.),
('K',"What do you say when you turn off my light?",.28,1.),
('N',"Good night, my little captain.",.16,.95),
('M',"Good night, my little captain.",.40,.90),
('K',"They both knew it.",.40,.92),
('K',"Ten seconds left. And then, I had an idea.",.30,1.),
('K',"Mom? I broke your favorite vase.",.45,.95),
('M',"That's okay, sweetheart. I love you.",.36,.90),
('N',"You did what?!",.45,1.),
('K',"That was my mom!",.24,1.),
('K',"I opened the door and she ran inside. And the other one just smiled, and walked out into the dark.",.50,1.),
('K',"She hugged me all night. We were safe. No cap.",.45,1.),
('K',"But this morning, mom made pancakes. And she said...",.34,1.),
('N',"Good morning, sweetheart.",.65,.88),
('K',"My mom never calls me sweetheart.",.55,.92),
('K',"So, who did I let in?",.60,.92)]
MUSIC=[(0,'dark'),(20,'chase'),(21,'dark'),(22,'warm'),(24,'dark')]
FX=[(0,6,.0,'creak',.8),(0,9,-.1,'hit',.8),(1,8,-.1,'whoosh',.5),(1,11,.0,'growl',.7),(2,2,.0,'ding',.6),(2,6,.4,'whoosh',.9),(2,8,-.05,'creak',.8),(3,10,.55,'knock',1.7),(4,7,-.1,'knock',.6),(5,0,-.05,'freeze',1.2),(5,6,.0,'sting',1.),(6,0,-.1,'creak',.6),(7,0,.0,'heart',1.4),(7,2,.0,'heart',1.4),(8,0,-.15,'knock',1.4),(9,3,.0,'creak',.6),(10,0,-.1,'dong',.7),(10,7,.0,'tick',1.2),(10,8,.0,'tick',1.2),(10,9,.0,'tick',1.2),(12,8,.2,'click',.9),(14,0,-.05,'freeze',.6),(15,0,.0,'sting',.9),(16,0,.0,'tick',1.2),(16,0,.4,'tick',1.2),(16,2,.0,'tick',1.2),(16,7,.0,'ding',.8),(17,2,.0,'crash',.35),(19,0,-.08,'hit',1.6),(19,1,.0,'knock',1.2),(20,3,.0,'ding',.8),(21,1,.0,'creak',1.),(21,10,.0,'freeze',.8),(21,14,.0,'stepf',1.),(21,15,.1,'stepf',.9),(21,17,-.1,'crash',.0),(21,18,.1,'dong',.6),(22,0,-.1,'shimmer',.6),(23,3,-.1,'pop',.5),(23,5,.0,'swish',.6),(24,0,-.05,'freeze',.5),(25,0,-.3,'crash',.6),(25,5,.0,'sting',1.2),(26,0,-.1,'heart',1.4),(26,4,.0,'growl',.9)]
EMO={0:'low',1:'scared',2:'fun',3:'low',4:'warm',5:'scared',6:'warm',7:'low',8:'scared',9:'low',10:'scared',11:'plain',12:'plain',13:'warm',14:'low',15:'low',16:'scared',17:'plain',18:'warm',19:'shout',20:'hype',21:'low',22:'warm',23:'fun',24:'warm',25:'low',26:'low'}
DUCK=('home',(1.75,1.2,.98),-.3,.9)
