import os;exec(open(os.environ.get('KIT','..')+'/lib.py').read())
def hook(c,t,l):
    floor(c,1190,(.93,.42,.62))
    p=90+70*W0(t,.9);txt(c,'FIGHTING OVER',540,400,190,INK,maxw=900);txt(c,'A SQUISHY?!',540,590,200,CR if 0 else INK,maxw=900,sc=1+.04*W0(t,2))
    k=22*W0(t,1.8)
    bot(c,190+k,1225,.78,40,(1,.2),.25,'grin',(-190,-120),(150,-190),-.12,t=t);bot(c,890+k,1225,.78,40,(-1,.2),.25,'grin',(-150,-190),(190,-120),.12,col=BL,t=t+1)
    w=420+p*.5;squish(c,540+k,1125,w,190-p*.35,LG)
def what(c,t,l):
    floor(c,1190,(.96,.84,.66));sq=.5+.5*W0(t,.7,-1.57)
    txt(c,'NEEDOH',540,470,260,OR,sc=max(.01,b(t,.35)),maxw=860);pill(c,540,1290,420,96,'SINCE 2017',72,INK,CR,b(t,1.7))
    h=390-150*sq;squish(c,540,1215,440+170*sq,h,PK)
    bot(c,540,1215-h+8,.62,10+60*sq,(0,.8),.1,'smile',(-210,-250-60*sq),(210,-250-60*sq),.06*W0(t,.7),t=t,sit=False)
def grow(c,t,l):
    floor(c,1190,(.10,.15,.70))
    p1=eo((t-.7)/.6);p2=eo((t-2.0)/1.5);h2=690*p2
    for x,h,col in((250,98*p1,CR),(520,h2,YE)):
        if h>2:rp(c,x-95,1190-h,190,h,24);fs(c,col)
    if p1>.5:txt(c,'+75%',250,1070,96,CR);txt(c,'2025',250,1252,66,CR)
    if p2>.05:txt(c,'+%d%%'%round(529*p2),520,1190-h2-30,130,YE,maxw=330);txt(c,'2026',520,1252,66,CR)
    bot(c,840,1200,.72,20+560*p2,(-.8,-.5+.5*p2),.0 if p2>.3 else .3,'open' if p2>.2 else 'flat',(-190,-200-80*p2),(190,-200-80*p2),.05*W0(t,1.2),t=t)
    txt(c,'US squishy toy sales, Jan-Sep. Source: Circana',540,1308,30,CR,'Montserrat')
def shop(c,t,l):
    floor(c,1190,(.90,.66,.06));p=cl((t-1.5)/1.6);left=round(200*(1-p))
    for r in range(3):
        y=720+r*150;rr(c,90,y,900,26,8,(.55,.32,.10))
        for k in range(10):
            i=r*10+k
            u=p*30-(29-i)
            if u<1:
                col=(PK,LG,BL,OR,PU)[(i*7)%5];o=max(0,u);squish(c,145+k*88,y-240*o,72*(1-o*.3),72,col,a=1-o)
    txt(c,str(left),540,500,300,INK);txt(c,'LEFT IN STOCK',540,580,70,INK)
    q=cl((t-1.5)/1.6);x,y=880,1120
    bot(c,250,1240,.62,40,(.6,-.9),0 if p>0 else .2,'open' if p>0 else 'smile',(-190,-230-80*p),(190,-230-80*p),.04*W0(t,1.5),t=t)
    if t>2.5:pill(c,690,1200,560,130,'GONE IN 2 HOURS',96,OR,CR,b(t,2.5),-.03)
def price(c,t,l):
    floor(c,1190,(.01,.29,.22));u=1.9
    pop(c,300,700,b(t,.1),-.04);rp(c,-190,-210,380,420,40);fs(c,CR);squish(c,0,10,190,150,LG);txt(c,'IN STORES',0,90,62,INK);txt(c,'UNDER $6',0,180,92,GR,maxw=330);c.restore()
    if t>u:
        g=b(t,u);pop(c,770,680,g*(1+.02*W0(t,2)),.05);rp(c,-215,-250,430,500,40);fs(c,YE);squish(c,-85,0,160,140,PK);squish(c,85,0,160,140,BL);txt(c,'RESELLER',0,85,62,INK);txt(c,'$61',0,215,150,OR);c.restore();pill(c,900,935,220,80,'FOR TWO',56,INK,CR,b(t,u+1.1),.05)
    bot(c,540,1300,.5,20 if t<u else 20+90*b(t,u),(0,0) if t<u else (.8,-.8),.2 if t<u else 0,'smile' if t<u else 'open',(-190,-130 if t<u else -290),(190,-130 if t<u else -290),0 if t<u else .06*W0(t,3),t=t)
def take(c,t,l):
    floor(c,1190,(.36,.18,.60));u=1.45
    pill(c,300,470,460,170,'FUN TOY',130,LG,INK,b(t,.7),-.04);pill(c,680,625,600,150,'HOURS IN LINE?',120,OR,CR,b(t,u+.3),.03)
    sq=.5+.5*W0(t,1.1);squish(c,330,1220,300+60*sq,230-60*sq,YE)
    bot(c,720,1230,.72,40,(-.8,.6) if t<u else (0,0),.1 if t<u else .55,'grin' if t<u else 'flat',(-330,-150+40*sq) if t<u else (-150,-60),(190,-110),0 if t<u else .08,t=t)
def g6(c,t,l):gauge(c,t,6,'flat')
def cta(c,t,l):
    floor(c,1190,(.93,.42,.62));txt(c,'WOULD YOU',540,440,210,INK,maxw=880);txt(c,'QUEUE?',540,690,280,INK,maxw=880)
    for k,col in enumerate((PU,LG,BL,OR)):
        x=930-k*235;bot(c,x,1240+0*k,.62,20+(18*W0(t,1,k)),(1,0) if k<3 else (0,0),.45 if k<3 else 0,'flat' if k<3 else 'open',(-120,-90),(120,-90) if k<3 else (190,-330+30*W0(t,2)),.05*W0(t,.5,k),col=col,t=t+k*.4)
run(dict(hook=hook,what=what,grow=grow,shop=shop,price=price,take=take,gauge=g6,cta=cta),dict(hook=PK,what=CR,grow=BL,shop=YE,price=GR,take=PU,gauge=OR,cta=PK),('grow','price','take'))
