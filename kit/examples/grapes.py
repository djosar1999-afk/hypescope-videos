import os;exec(open(os.environ.get('KIT','..')+'/lib.py').read())
rng=random.Random(3);ST=[(rng.random()*W,rng.random()*1100,rng.uniform(3,8),rng.random()*6) for _ in range(60)]
def night(c,t):
    for x,y,r,p in ST:circ(c,x,y,r,CR,a=.45+.4*W0(t,.4,p))
def table(c,y,plate=True):
    rr(c,150,y,40,330,8,(.45,.25,.10));rr(c,890,y,40,330,8,(.45,.25,.10));rp(c,70,y-30,940,60,20);fs(c,(.65,.38,.16))
    if plate:
        el(c,540,y-36,190,24);fs(c,CR)
        for k,(dx,dy) in enumerate(((-110,0),(-55,0),(0,0),(55,0),(110,0),(-82,-48),(-27,-48),(28,-48),(83,-48),(-55,-96),(0,-96),(55,-96))):grape(c,540+dx,y-66+dy,31)
def hook(c,t,l):
    night(c,t);floor(c,1230,(.20,.15,.42));txt(c,'AT MIDNIGHT...',540,420,170,YE,maxw=880);pill(c,540,560,820,150,'UNDER THE TABLE',120,PK,INK,b(t,1.7),-.02)
    n=-60+50*b(t,.3);bot(c,540,1260,.62,max(0,n+60)*.1,(.7*W0(t,.5),-.3),.05,'smile',(-190,-70),(190,-70),.05*W0(t,.7),t=t);table(c,900)
def clock(c,t,l):
    floor(c,1230,(.01,.30,.23));x,y=540,770;D=l[0]['t1']-l[0]['t0'];n=12*cl((t-2.0)/2.5)
    circ(c,x,y,395,INK);circ(c,x,y,380,CR)
    for i in range(12):
        q=-math.pi/2+(i+1)*math.pi/6;g=b(t,.15+i*.05);on=n>=i+1
        pu=1+.35*max(0,1-abs(n-i-1)*1.2) if n>0 else 1
        if g>0:grape(c,x+math.cos(q)*300,y+math.sin(q)*300,46*g*pu,YE if on else LG,i+1)
    for q,le,w in((-math.pi/2+2*math.pi*cl((t-.0)/2)*2,215,20),(-math.pi/2-(1-cl(t/2))*math.pi/3,140,28)):line(c,[(x,y),(x+math.cos(q)*le,y+math.sin(q)*le)],INK,w)
    circ(c,x,y,24,OR)
    bot(c,130,1320,.42,20,(0,-1),0,'open',(-220,-300+40*W0(t,2.4)),(220,-300-40*W0(t,2.4)),0,t=t)
    if n>0:txt(c,'1 GRAPE PER BELL',540,335,84,YE,maxw=860)
gr=[(rng.uniform(80,1000),rng.uniform(0,1.8),rng.uniform(36,52),rng.choice((LG,PU,LG)),k) for k in range(95)]
def farm(c,t,l):
    floor(c,1190,(.90,.66,.06));txt(c,'1909',560,480,235,INK,sc=max(b(t,.5),.01));txt(c,'WAY TOO MANY GRAPES',540,590,100,INK,maxw=880,a=cl((t-2.4)/.3))
    bot(c,540,1250,.85,20+50*cl(t/3),(.5*W0(t,.6),-.6),0,'open' if t>1.8 else 'smile',(-210,-300-30*W0(t,2)),(210,-300+30*W0(t,2)),.05*W0(t,1),t=t,hat='straw')
    for x,d,r,col,k in gr:
        u=t-1.0-d
        if u<0:continue
        dd=abs(x-540)/460;yy=1290-(k//19)*62*(.55+.45*dd)+20
        grape(c,x,min(yy,-60+1700*u*u),r,col)
def heart(c,x,y,s,a=1):
    c.new_path();c.move_to(x,y+s*.9);c.curve_to(x-s*1.5,y-s*.1,x-s*.8,y-s*1.1,x,y-s*.35);c.curve_to(x+s*.8,y-s*1.1,x+s*1.5,y-s*.1,x,y+s*.9);c.close_path();fs(c,OR,lw=8,a=a)
def love(c,t,l):
    floor(c,1230,(.93,.42,.62));u=1.75;d=b(t,.35)
    txt(c,'NOW IT\'S FOR LOVE',540,450,150,INK,maxw=880,a=cl((t-u-.3)/.25))
    if t>u:
        for k in range(9):
            q=(t-u+k*.31)%2.0;heart(c,130+k*103+20*W0(t,.5,k),840-330*q*.9,24+(k%3)*12,cl(1.6-q))
    bot(c,540,1260,.62,0,(0,-.6) if t>u else (.6*W0(t,.6),0),.0,'grin' if t>u else 'smile',(-120,-120),(120,-120),.06*W0(t,.8),t=t)
    table(c,900-520*(1-d))
def take(c,t,l):
    floor(c,1190,(.90,.66,.06))
    for i,(s,d) in enumerate((('CHEAP',.75),('SILLY',1.6),('NO RESOLUTIONS',2.6))):
        g=b(t,d)
        if g>0:
            pop(c,540,335+i*140,g);rp(c,-400,-62,800,124,34);fs(c,CR);line(c,[(-350,0),(-325,28),(-275,-30)],(.02,.55,.30),20);txt(c,s,-230,35,96,INK,al=0,maxw=590);c.restore()
    q=(t%1.15)/1.15;hx=150+190*.8
    bot(c,540,1240,.72,20,(.2,-1),0,'open' if q>.55 else 'smile',(-200,-120),(210,-230-60*(q<.2)),-.05,t=t);
    gx=691-150*q;gy=1075-620*q*(1-q)*1.6-90*q
    if q<.93:grape(c,gx,gy,24)
def g8(c,t,l):gauge(c,t,8,'grin')
def safe(c,t,l):
    floor(c,1190,(.96,.84,.66));u=1.35;p=eo((t-u)/.35);txt(c,'CHEW SLOWLY',540,440,170,INK,maxw=860);txt(c,'LITTLE KIDS? CUT LENGTHWISE',540,565,90,OR,maxw=880,a=cl((t-u-.45)/.2))
    for k in(-1,1):
        c.save();c.translate(540+k*(4+75*p),800);c.rotate(k*.12*p);c.rectangle(-300 if k<0 else 0,-300,300,600);c.clip();el(c,0,0,140,185);fs(c,LG,lw=14)
        if p>0:el(c,k*6,0,100,145);c.set_source_rgb(.80,.93,.62);c.fill();line(c,[(k*0,-150),(k*0,150)],INK,14)
        c.restore()
    ky=560+330*eo((t-u+.25)/.3)
    if t>u-.25 and t<u+.5:rr(c,532,ky-260,16,330,6,(.6,.62,.68));rr(c,518,ky-420,44,170,16,INK)
    bot(c,540,1270,.45,20,(0,-1),.1,'smile',(-200,-130),(200,-300),0,t=t)
def cta(c,t,l):
    night(c,t);floor(c,1230,(.20,.15,.42))
    for k,(x,y,d,col) in enumerate(((200,520,.1,PK),(860,460,.45,YE),(540,400,.9,LG),(260,420,1.4,OR),(820,560,1.6,PK))):firework(c,x,y,d,t,col)
    txt(c,'ARE YOU IN?',540,650,240,CR,maxw=880);bot(c,540,1260,.62,0,(0,0),0,'grin',(-190,-70),(190,-300+30*W0(t,2)),.06*W0(t,.8),t=t,hat=None);table(c,900)
run(dict(hook=hook,clock=clock,farm=farm,love=love,take=take,gauge=g8,safe=safe,cta=cta),dict(hook=NI,clock=GR,farm=YE,love=PK,take=YE,gauge=OR,safe=CR,cta=NI),('hook','clock','cta'))
