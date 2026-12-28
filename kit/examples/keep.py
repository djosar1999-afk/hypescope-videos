import os;exec(open(os.environ.get('KIT','..')+'/lib.py').read())
def stamp(c,t,d,s,col,y=1130):
    if t<d:return
    q=eo((t-d)/.16);pop(c,540,y,1+1.4*(1-q),-.07);rp(c,-370,-95,740,190,30);c.set_source_rgba(*CR,q);c.fill_preserve();c.set_source_rgba(*col,q);c.set_line_width(20);c.stroke();txt(c,s,0,62,165,col,a=q,maxw=640);c.restore()
def hook(c,t,l):
    floor(c,1190,(.20,.15,.42))
    for k,(x,y,col) in enumerate(((180,480,PK),(900,430,YE),(540,360,LG),(240,700,OR),(860,720,PK),(500,520,YE))):firework(c,x,y,.0+k*.55,t+.35,col)
    pop(c,540,560,max(b(t+.3,.0),.01));txt(c,'2027',0,120,400,YE,maxw=880);c.restore()
    pill(c,235,830,390,125,'LEAVE IT?',100,OR,CR,b(t,1.7),-.05);pill(c,845,830,390,125,'KEEP IT?',100,LG,INK,b(t,2.4),.05)
    bot(c,540,1240,.60,10+25*abs(W0(t,1)),(.8*W0(t,.45),0),0,'grin',(-220,-300+30*W0(t,2)),(220,-300-30*W0(t,2)),.06*W0(t,1),t=t,hat='party')
def bucket(c,t,l):
    floor(c,1190,(.90,.66,.06));d=l[0]['t1']-l[0]['t0']-.45;x,y=400,1180
    rng=random.Random(5)
    for k in range(26):
        px=x+rng.uniform(-165,165);py=660-60*math.cos((px-x)/110)-rng.random()*40-14*abs(W0(t,1.3,k));el(c,px,py,42,38);fs(c,CR,lw=8)
    c.new_path();c.move_to(x-215,680);c.line_to(x+215,680);c.line_to(x+155,1180);c.line_to(x-155,1180);c.close_path();fs(c,OR,lw=12)
    c.save();c.new_path();c.move_to(x-215,680);c.line_to(x+215,680);c.line_to(x+155,1180);c.line_to(x-155,1180);c.close_path();c.clip()
    for k in(-2,0,2):
        c.new_path();c.move_to(x+k*70-28,680);c.line_to(x+k*70+28,680);c.line_to(x+k*50+20,1180);c.line_to(x+k*50-20,1180);c.close_path();c.set_source_rgb(*CR);c.fill()
    c.restore();txt(c,'POPCORN BUCKET',540,410,150,INK,maxw=880)
    pill(c,610,610,330,150,'$39.95',125,INK,YE,b(t,.35),.12)
    bot(c,835,1240,.68,30+30*b(t,.6),(-.9,.1),.1 if t<1.6 else .5,'open' if t<1.6 else 'flat',(-190,-200),(190,-110),-.05,t=t,col=BL)
    stamp(c,t,d,'LEAVE IT',OR,1125)
def old(c,t,l):
    floor(c,1190,(.93,.42,.62));d=l[0]['t1']-l[0]['t0']-.45;q=cl((t-.6)/1.3);yr=round(2026-10*eo(q))
    pop(c,540,520,1);rp(c,-330,-190,660,380,46);fs(c,CR,lw=12);rr(c,-324,-184,648,95,40,OR);txt(c,str(yr),0,145,240,INK);c.restore()
    for x in(400,680):rr(c,x-16,300,32,80,14,INK)
    sh=t>2.0 and t<4.6
    bot(c,540,1240,.78,20,(0,0),0 if t<4.6 else .5,'grin' if sh else ('smile' if t<4.6 else 'flat'),(-210,-230),(210,-230) if not sh else (215,-330+20*W0(t,2)),.07*W0(t,1) if sh else 0,t=t,hat='shades' if sh else None)
    if 3.0<t<d:pill(c,830,800,360,120,'CUTE.',100,YE,INK,b(t,3.0),.08)
    stamp(c,t,d,'LEAVE IT',OR,1125)
def sq(c,t,l):
    floor(c,1190,(.10,.15,.70));d=l[0]['t1']-l[0]['t0']-.45;p=.5+.5*W0(t,1)
    for i,(s,u) in enumerate((('NO SCREEN',.95),('NO BATTERY',1.75),('NO UPDATES',2.55))):pill(c,540,400+i*140,640,118,s,92,(YE,PK,LG)[i],INK,b(t,u),(-.02,.02,-.02)[i])
    squish(c,320,1215,330+70*p,290-90*p,PK);bot(c,740,1240,.80,30,(-.9,.5),.05,'grin',(-340,-180+70*p),(190,-120),-.05,t=t)
    stamp(c,t,d,'KEEP IT',(.02,.50,.28),1125)
def meme(c,t,l):
    floor(c,1190,(.01,.30,.23));d=2.35
    if t>.3:
        g=b(t,.3);pop(c,330,420,g);rp(c,-240,-85,480,170,50);fs(c,YE);txt(c,'YOU LIKE IT?',0,40,105,INK,maxw=410);c.restore()
    if t>1.4:
        g=b(t,1.4);pop(c,740,620,g);rp(c,-270,-100,540,200,54);fs(c,CR);txt(c,'NOT REALLY.',0,50,135,INK,maxw=460);c.restore()
    bot(c,280,1240,.78,20,(1,-.2),0 if t<1.4 else .3,'grin' if t<1.4 else 'sad',(-200,-280 if t<1.4 else -90),(200,-280 if t<1.4 else -90),0,t=t)
    bot(c,810,1240,.78,20,(-.8,0),.5,'flat',(-150,-90),(150,-90),0,col=BL,t=t+1)
    stamp(c,t,d,'KEEP IT',(.02,.50,.28),1125)
def cta(c,t,l):
    floor(c,1190,(.96,.84,.66));txt(c,'WHAT STAYS',540,430,200,INK,maxw=880);txt(c,'IN 2026?',540,665,235,OR,maxw=880)
    bot(c,540,1250,.62,15+15*W0(t,1),(0,.3),0,'grin',(-150,-90),(120,60+25*W0(t,2)),.08*W0(t,.6),t=t,hat='party')
run(dict(hook=hook,bucket=bucket,old=old,squish=sq,meme=meme,cta=cta),dict(hook=NI,bucket=YE,old=PK,squish=BL,meme=GR,cta=CR),('hook','squish','meme'))
