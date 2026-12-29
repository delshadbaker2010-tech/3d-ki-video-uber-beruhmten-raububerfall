"""new world, story 1: when the siren rings, nobody moves"""
TITLE='siren';NEW=1
LINES=[('K',"In this town, when the siren rings, nobody moves.",.22,1.),
('K',"Sixty seconds. No walking. No talking. Not even a sneeze.",.24,1.),
('K',"Because that's when the giant comes. And he only sees what moves.",.30,1.),
('K',"Last year, Bob scratched his nose. We only found his shoes.",.36,1.),
('K',"Yesterday, it rang at the worst possible moment.",.40,1.),
('K',"I was standing on one leg. Grandpa was drinking soup. And Greg...",.14,1.),
('R',"Don't look at me!",.36,1.),
('K',"Boom. Boom. Boom.",.40,.95),
('K',"He stopped right in front of me.",.34,.95),
('K',"And then, a fly landed on my nose.",.36,1.),
('K',"Thirty seconds. My leg was shaking. Nobody was breathing.",.30,1.),
('K',"Ten seconds. We almost made it.",.36,1.),
('K',"But then I saw the ball. And behind the ball, little Rosie.",.16,1.),
('T',"My ball!",.30,1.),
('K',"The giant turned his head. He saw her.",.36,.95),
('K',"She was only six years old. So I did the dumbest thing of my life.",.24,1.),
('K',"Hey! Big guy! Over here!",.22,1.),
('K',"And I ran! Huss! Huss! Huss!",.26,1.),
('K',"But nobody outruns a giant.",.34,.95),
('K',"His hand came down. And everything went dark.",.60,.95),
('K',"He lifted me up. Higher than the clock tower. And then he whispered...",.45,1.),
('D',"Tag! You are it!",.50,.80),
('K',"Wait. What?",.40,1.),
('K',"He never ate anybody. He was just a kid. And he only wanted to play.",.34,1.),
('K',"Bob was up there too. He was winning.",.36,1.),
('K',"So now, we all play with him. Every evening.",.40,1.),
('K',"But this morning, the giant was shaking. And he pointed at the mountains.",.36,1.),
('D',"My big brother is coming. And he does not play.",.55,1.),
('K',"The siren is ringing again. So if you can hear it too...",.40,1.),
('K',"Don't move.",.55,.95)]
MUSIC=[(0,'dark'),(4,'fun'),(5,'dark'),(17,'chase'),(19,'dark'),(23,'warm'),(26,'dark')]
FX=[(0,4,.0,'siren',.9),(0,7,-.05,'freeze',1.2),(1,0,.0,'tick',.8),(1,1,.1,'tick',.8),(1,2,.0,'freeze',.6),(2,4,-.1,'gstep',1.),(2,6,.0,'gstep',1.),(3,3,.0,'scratch',.35),(3,5,.15,'gstep',1.6),(3,7,-.1,'poof',.8),(4,2,.0,'siren',.9),(5,0,-.1,'freeze',1.2),(5,6,.0,'tick',.7),(5,10,-.05,'creak',1.1),(6,0,.0,'boing',.6),(7,0,.0,'gstep',1.8),(7,1,.0,'gstep',2.),(7,2,.0,'gstep',2.4),(8,1,.0,'gstep',1.4),(8,3,.1,'growl',1.),
 (9,2,-.3,'buzz',1.),(9,4,.0,'buzz',.9),(10,0,.0,'tick',1.),(10,0,.5,'tick',1.),(10,2,.0,'heart',1.4),(10,6,.0,'heart',1.4),(11,0,.0,'tick',1.),(11,0,.5,'tick',1.),(11,2,.0,'gstep',.8),(12,4,.0,'boing',.8),(12,5,.35,'boing',.6),(13,0,-.2,'hit',.7),(14,1,.0,'creak',1.4),(14,5,.0,'sting',1.2),(15,6,.0,'riser',.7),(16,0,-.05,'hit',1.),(17,0,-.1,'gstep',1.2),(17,3,.1,'gstep',1.6),(17,4,.1,'gstep',1.6),(17,5,.1,'gstep',1.6),(18,1,.0,'gstep',1.4),(18,4,.0,'gstep',1.6),(19,1,.0,'fall',1.1),(19,3,.2,'hit',1.6),(20,0,-.1,'whoosh',1.),(20,4,-.1,'whoosh',.8),(20,9,.0,'growl',.8),
 (21,0,-.1,'boing',.8),(22,0,-.1,'scratch',1.),(23,4,.0,'shimmer',.7),(24,0,-.1,'pop',.8),(24,6,.0,'ding',.8),(25,2,.1,'gstep',.6),(25,5,.1,'gstep',.6),(26,4,.0,'heart',1.4),(26,8,-.1,'whoosh',.7),(27,3,-.1,'growl',1.3),(27,6,.0,'gstep',2.2),(28,1,.0,'siren',1.),(29,0,-.05,'freeze',1.5)]
EMO={0:'low',1:'low',2:'scared',3:'fun',4:'sigh',5:'fun',6:'angry',7:'low',8:'scared',9:'low',10:'scared',11:'plain',12:'scared',13:'fun',14:'low',15:'plain',16:'shout',17:'hype',18:'low',19:'scared',20:'scared',21:'fun',22:'laugh',23:'warm',24:'laugh',25:'warm',26:'low',27:'scared',28:'scared',29:'low'}
DUCK=('oneleg',(-4.0,-.6,.08),.7,1.5)
