"""cinema look, one complete story: in this town you disappear when you laugh"""
TITLE='laugh';NEW=1;CINE=1
LINES=[('K',"In this town, if you laugh, you disappear.",.40,1.),
('K',"So nobody ever laughs. Even our clown is serious.",.36,1.),
('K',"Once, my teacher farted in class. It was the hardest day of my life.",.44,1.),
('K',"Three years ago, my dad told a joke at dinner. And then he laughed at it himself.",.36,1.),
('K',"Poof. Only his shoes were left.",.60,.97),
('K',"Since that day, mom still puts a plate on the table for him. Every evening.",.60,1.),
('K',"And my best friend Greg? He is the funniest kid in town. That is really dangerous.",.44,1.),
('G',"Bro. Do not look now. But there is a duck on his head.",.44,1.),
('K',"I bit my tongue. I thought about homework. I thought about cold soup. I did not laugh.",.50,1.),
('K',"But Greg did.",.40,.97),
('G',"Ha ha ha! Bro! Look at the duck! Ha ha ha!",.36,1.),
('K',"And my best friend was gone.",.70,.96),
('K',"That night, I could not sleep. And then, at midnight, my phone rang.",.50,1.),
('K',"It was Greg.",.60,.97),
('G',"Bro! Why is nobody coming? It is so nice here!",.40,1.),
('K',"Nice? Greg, where are you?",.36,1.),
('G',"I do not know! But everybody is laughing. And there is free pizza. And bro? Your dad is here.",.80,1.),
('K',"My dad was not gone. He was waiting for us. For three years.",.60,.97),
('K',"So I only had to laugh. Easy, right?",.44,1.),
('K',"I watched funny videos. Nothing. Lily tickled my feet. Nothing. I put the duck on my own head. Nothing.",.50,1.),
('K',"When you do not laugh for three years, you forget how it works.",.60,.97),
('L',"Captain? What was dad's last joke?",.50,1.),
('K',"Only mom knew it. And she had never told it to anyone.",.50,1.),
('M',"Dad asked me: why do ducks have feathers?",.70,1.),
('M',"To cover their butt quacks.",1.50,.92),
('K',"It was quiet. It was the worst joke in the whole world.",.60,1.),
('K',"And then, for the first time in three years, my mom laughed.",.40,.97),
('M',"Ha ha ha! Butt quacks! Ha ha ha!",.36,1.),
('K',"Then Lily. Then me. And then... poof!",.70,1.),
('K',"And there he was. In his socks.",.60,.97),
('D',"Took you long enough. Did you bring my shoes?",.80,1.),
('K',"I sent the joke to the whole town. One hour later, the town was empty. Only shoes everywhere.",.50,1.),
('K',"Only our mayor is still there. He does not get the joke.",.70,1.),
('K',"In your world, nobody disappears when they laugh. Only the sadness does. So tell me: who makes you laugh the most?",.90,.96)]
EMO={0:'plain',1:'plain',2:'fun',3:'fun',4:'low',5:'sad',6:'fun',7:'low',8:'scared',9:'low',10:'laugh',11:'sad',12:'low',13:'low',14:'hype',15:'scared',16:'hype',17:'sad',18:'hype',19:'fun',20:'sad',21:'plain',22:'low',23:'warm',24:'warm',25:'low',26:'warm',27:'laugh',28:'hype',29:'warm',30:'warm',31:'hype',32:'fun',33:'warm'}
MUSIC=[(0,'fun'),(1,'dark'),(2,'fun'),(4,'dark'),(5,'sad'),(6,'fun'),(9,'dark'),(11,'sad'),(12,'dark'),(14,'fun'),(17,'sad'),(18,'fun'),(20,'sad'),(22,'dark'),(23,'sad'),(25,'dark'),(26,'warm'),(28,'chase'),(29,'warm'),(31,'fun'),(33,'warm')]
FX=[(0,7,-.05,'poof',1.2),(0,0,.0,'pop',.3),(1,7,-.05,'womp',.5),(2,3,-.05,'fart',1.3),(2,9,-.05,'heart',.8),(3,13,-.05,'boing',.6),(4,0,-.10,'poof',1.3),(4,3,-.05,'sting',.7),(5,5,-.05,'ding',.6),(6,8,-.05,'pop',.7),(6,15,-.05,'sting',.5),(7,8,-.05,'quack',1.),(8,3,-.05,'creak',.5),(8,7,-.05,'pop',.6),(8,12,-.05,'pop',.6),(9,0,-.05,'riser',.6),(11,0,-.18,'poof',1.4),(11,5,-.05,'fade',.9),(12,8,-.05,'tick',.9),(12,11,-.30,'ring',1.1),(13,0,-.08,'hit',.9),(14,0,-.10,'shimmer',.8),(16,7,-.05,'pop',.7),(16,12,-.05,'ding',.9),(16,14,-.05,'scratch',.6),(16,18,-.05,'sting',.7),(17,7,-.05,'heart',1.),(18,7,-.05,'boing',.6),(19,4,-.05,'womp',.4),(19,9,-.05,'hit',.4),(19,13,-.05,'quack',1.),(19,18,-.05,'hit',.5),(20,9,-.05,'fade',.7),(22,1,-.05,'shimmer',.5),(24,3,-.05,'quack',.8),(25,0,-.02,'tick',.9),(25,0,-.80,'caw',.8),(26,5,-.05,'shimmer',.8),(28,1,-.05,'pop',.7),(28,3,-.05,'pop',.7),(28,6,-.08,'poof',1.5),(29,0,-.05,'heart',1.),(29,6,-.05,'pop',.8),(30,8,-.05,'ding',.6),(31,1,-.05,'whoosh',.8),(31,8,-.05,'poof',.9),(31,10,-.05,'poof',.9),(31,12,-.05,'poof',1.),(31,14,-.05,'fade',.7),(32,2,-.05,'creak',.6),(32,7,-.05,'quack',.8),(33,4,-.05,'pop',.5),(33,10,-.05,'shimmer',.9),(33,14,-.05,'heart',1.)]
COL={}
DUCK=('shoesall',(.62,-1.35,.0),-.3,1.1)
