"""story 1: "In this town, if people forget you, you disappear." (speaker, text, pause after, speed)
K = the boy "Captain" and narrator, G = grandpa, R = Greg, C = crowd"""
TITLE='forget'
LINES=[('K',"In this town, if people forget you, you disappear.",0.1,1.0),
('K',"Piece by piece.",0.18,1.0),
('K',"My teacher vanishes every summer.",0.12,1.05),
('K',"The dentist? Nobody has seen him in two years.",0.12,1.05),
('K',"And don't even ask about Greg.",0.1,1.05),
('R',"I'm right here!",0.25,1.05),
('K',"So everybody does crazy stuff to be remembered.",0.3,1.05),
('K',"Somebody even screams Tung Tung Tung Sahur. At three in the morning!",0.12,1.05),
('K',"But my grandpa just tells jokes. Terrible jokes.",0.12,1.05),
('G',"Why did the fish cross the road? It didn't. It's a fish!",0.45,1.0),
('K',"He calls me Captain. Because of my paper hat.",0.3,1.0),
('K',"Then one morning, I could see right through his hand.",0.3,0.97),
('K',"People had stopped visiting him.",0.25,0.97),
('K',"So I told his jokes to the whole town.",0.15,1.05),
('C',"It's a fish!",0.25,1.0),
('K',"And Grandpa came back!",0.35,1.0),
('K',"But the next day, my feet were gone.",0.3,0.97),
('K',"That made no sense. Mom remembered me. My friends remembered me. Even Greg remembered me.",0.15,1.08),
('K',"So who was forgetting me?",0.55,0.93),
('G',"Hello there, young man. Do I know you?",0.75,0.9),
('K',"It only takes one person, if it's the right one.",0.4,0.9),
('K',"The doctor said he would forget a little more every day.",0.2,0.95),
('K',"First my birthday. Then my name. Then my face.",0.35,0.88),
('K',"So I told him his own joke. Every single day.",0.35,0.93),
('K',"Grandpa, why did the fish cross the road?",0.6,0.85),
('G',"I'm sorry. I don't know.",0.6,0.82),
('K',"Soon, only my hat was left.",0.6,0.85),
('G',"That hat. I don't remember your name.",0.45,0.82),
('G',"But I know that I love you, Captain.",0.9,0.8),
('K',"And I came back. All of me.",0.6,0.92),
('K',"He still asks me every morning.",0.2,0.95),
('G',"Hello there, young man. Do I know you?",0.35,0.92),
('K',"And every morning, I sit down and tell him.",0.12,0.95)]
MUSIC=[(0,'fun'),(10,'soft'),(11,'sad'),(13,'fun'),(16,'soft'),(18,'sad'),(28,'warm')]
FX=[(0,7,.0,'fade',1),(1,2,.35,'poof',1),(2,2,.1,'fade',.9),(3,0,-.1,'whoosh',.8),(4,0,-.1,'whoosh',.8),(5,0,-.08,'pop',1.3),(6,0,-.1,'boing',.9),(6,6,-.05,'whoosh',.8),(9,9,.0,'boing',.8),(10,0,-.1,'whoosh',.7),(10,3,.0,'pop',1),(11,5,-.05,'fade',.9),(12,0,-.1,'whoosh',.5),(13,0,-.1,'whoosh',.8),(14,0,-.05,'pop',1.2),(15,0,.0,'shimmer',1.2),(16,4,.0,'fade',1),(17,0,-.1,'whoosh',.6),(17,7,-.1,'whoosh',.6),(17,11,-.05,'pop',1),(19,7,.35,'crash',1.1),(19,7,.05,'heart',1.4),(20,0,-.3,'waves',.7),(22,1,.25,'fade',.7),(22,4,.25,'fade',.7),(22,7,.25,'fade',.7),(23,7,-.05,'rain',1.),(24,0,-.2,'waves',.6),(26,0,-.1,'fade',.9),(26,4,.35,'poof',.4),(27,0,-.1,'waves',.6),(28,8,.15,'shimmer',.8),(29,0,-1.0,'riser',.7),(29,0,.45,'shimmer',1.3),(32,8,-.1,'whoosh',.7),(7,0,-0.1,'whoosh',0.9),(7,3,0.0,'tung',1.0),(7,4,0.0,'tung',1.0),(7,5,0.0,'tung',1.0)]
EMO={1:'low',2:'fun',3:'fun',4:'sigh',5:'angry',6:'fun',7:'hype',8:'sigh',9:'laugh',10:'warm',11:'low',12:'sad',13:'hype',15:'hype',16:'scared',17:'plain',18:'low',19:'warm',20:'sad',21:'sad',22:'sad',23:'warm',24:'warm',25:'sad',26:'cry',27:'sad',28:'warm',29:'warm',30:'warm',31:'warm',32:'warm'}
DUCK=('askgreg',(1.05,.3,0),-.4,1.1)
