import re,sys,os,json,math,random,subprocess
V=sys.argv[1];os.makedirs(V,exist_ok=True)
import cairocffi as C, json, math, subprocess, sys, os, random
W,H,F=1080,1920,30
T=json.load(open(V+'/t.json'));END=T[-1]['t1']+1.0
INK=(.075,.06,.10);OR=(1,.31,.12);CR=(1,.95,.86);BL=(.15,.22,.93);YE=(1,.80,.16)
order=[]
for j in T:
    if j['scene'] not in order:order.append(j['scene'])
S={s:[j for j in T if j['scene']==s] for s in order}
st={s:(0 if i==0 else S[s][0]['t0']-.15) for i,s in enumerate(order)}
bnd=[round(st[s]*F) for s in order]+[round(END*F)]
cl=lambda x:max(0,min(1,x))
eo=lambda x:1-(1-cl(x))**3
def back(x):
    x=cl(x)-1;return 1+2.2*x**3+1.2*x**2
def txt(c,s,x,y,z,col,font='Anton',al=.5,a=1,sc=1,rot=0,maxw=None):
    c.save();c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL if font=='Anton' else C.FONT_WEIGHT_BOLD);c.set_font_size(z)
    w=c.text_extents(s)[4]
    if maxw and w>maxw:z*=maxw/w;c.set_font_size(z);w=maxw
    c.translate(x,y);c.rotate(rot);c.translate(0,-z*.36);c.scale(sc,sc);c.translate(0,z*.36)
    c.move_to(-w*al,0);c.set_source_rgba(*col,a);c.show_text(s);c.restore();return w
def rr(c,x,y,w,h,r,col,a=1):
    if w<=0:return
    r=min(r,w/2,h/2);c.new_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path();c.set_source_rgba(*col,a);c.fill()
def circ(c,x,y,r,col,lw=None,a=1):
    c.new_path();c.arc(x,y,max(r,0),0,2*math.pi);c.set_source_rgba(*col,a)
    if lw:c.set_line_width(lw);c.stroke()
    else:c.fill()
def scope(c,x,y,r,col,lw):
    circ(c,x,y,r,col,lw);c.set_line_width(lw)
    for k in range(4):
        q=k*math.pi/2;c.move_to(x+math.cos(q)*r*.82,y+math.sin(q)*r*.82);c.line_to(x+math.cos(q)*r*1.2,y+math.sin(q)*r*1.2);c.stroke()
def brand(c,col):
    scope(c,92,196,24,col,7);txt(c,'HypeScopeTV',136,211,42,col,'Montserrat',0)
PK=(1,.55,.72);GR=(.02,.40,.31);NI=(.10,.08,.26);PU=(.45,.25,.72);DOR=(.82,.20,.05);LG=(.55,.82,.36)
W0=lambda t,f=1,p=0:math.sin(t*f*2*math.pi+p)
def fs(c,col,o=INK,lw=10,a=1):
    c.set_source_rgba(*col,a);c.fill_preserve()
    if lw:c.set_source_rgba(*o,a);c.set_line_width(lw);c.stroke()
    else:c.new_path()
def rp(c,x,y,w,h,r):
    r=min(r,w/2,h/2);c.new_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def el(c,x,y,rx,ry,rot=0):
    c.new_path();c.save();c.translate(x,y);c.rotate(rot);c.scale(max(rx,.01),max(ry,.01));c.arc(0,0,1,0,2*math.pi);c.restore();c.close_path()
def line(c,p,col,lw,close=False):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.new_path();c.move_to(*p[0])
    for q in p[1:]:c.line_to(*q)
    if close:c.close_path()
    c.set_source_rgb(*col);c.set_line_width(lw);c.stroke();c.set_line_cap(C.LINE_CAP_BUTT)
def bot(c,x,y,s=1,neck=70,look=(0,0),lid=.12,mood='smile',al=(-190,-150),ar=(190,-150),tilt=0,col=OR,hat=None,t=0,sit=False):
    c.save();c.translate(x,y);c.scale(s,s)
    if (t+x*.01)%2.6<.12:lid=1
    if not sit:
        el(c,0,0,190,22);c.set_source_rgba(*INK,.22);c.fill()
        for k in(-1,1):
            line(c,[(k*48,-85),(k*52,-28)],INK,34);rp(c,k*62-48,-44,96,44,22);fs(c,YE)
    for k,h in((-1,al),(1,ar)):
        for col2,lw in((INK,44),(col,24)):
            c.set_line_cap(C.LINE_CAP_ROUND);c.new_path();c.move_to(k*95,-225);c.curve_to(k*165,-215,h[0]*1.05,h[1]+60,h[0],h[1]);c.set_source_rgb(*col2);c.set_line_width(lw);c.stroke();c.set_line_cap(C.LINE_CAP_BUTT)
        el(c,h[0],h[1],27,27);fs(c,CR,lw=9)
    rp(c,-48,-300-neck,96,neck+50,10);fs(c,BL if col!=BL else PK)
    for q in range(int((neck+20)//34)):line(c,[(-40,-295-neck+q*34+30),(40,-295-neck+q*34+30)],INK,7)
    rp(c,-115,-300,230,235,95);fs(c,col)
    scope(c,0,-175,34,CR,9)
    c.translate(0,-300-neck);c.rotate(tilt)
    rp(c,-62,-306,124,60,18);fs(c,YE);rp(c,-155,-272,310,285,88);fs(c,col,lw=11)
    el(c,0,-158,96,96);fs(c,CR,lw=13)
    c.save();el(c,0,-158,90,90);c.clip()
    lx,ly=look;el(c,lx*34,-158+ly*30,54,54);c.set_source_rgb(*(BL if col!=BL else OR));c.fill();el(c,lx*40,-158+ly*35,28,28);c.set_source_rgb(*INK);c.fill();el(c,lx*40-14,-172+ly*35,11,11);c.set_source_rgb(*CR);c.fill()
    if lid>0:
        c.rectangle(-100,-260,200,8+190*lid);c.set_source_rgb(*[v*.82 for v in col]);c.fill();line(c,[(-100,-252+190*lid),(100,-252+190*lid)],INK,10)
    c.restore()
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(11);c.set_source_rgb(*INK);c.new_path()
    if mood=='smile':c.arc(0,-52,34,.25*math.pi,.75*math.pi);c.stroke()
    elif mood=='flat':c.move_to(-28,-28);c.line_to(28,-28);c.stroke()
    elif mood=='sad':c.arc(0,-2,30,1.25*math.pi,1.75*math.pi);c.stroke()
    elif mood=='open':el(c,0,-28,30,22);c.fill()
    elif mood=='grin':c.move_to(-46,-42);c.curve_to(-30,2,30,2,46,-42);c.close_path();c.fill()
    c.set_line_cap(C.LINE_CAP_BUTT)
    if hat=='party':
        c.new_path();c.move_to(-70,-295);c.line_to(0,-450);c.line_to(70,-295);c.close_path();fs(c,PK);el(c,0,-450,26,26);fs(c,YE)
    if hat=='straw':el(c,0,-282,210,38);fs(c,YE);rp(c,-95,-375,190,95,40);fs(c,YE);line(c,[(-88,-300),(88,-300)],OR,18)
    if hat=='shades':
        rp(c,-150,-225,300,118,40);fs(c,INK);line(c,[(-95,-200),(-55,-140)],CR,12);line(c,[(60,-200),(95,-145)],CR,12)
    c.restore()
def squish(c,x,y,w,h,col,face=True,a=1):
    rp(c,x-w/2,y-h,w,h,min(w,h)*.34);fs(c,col,lw=11,a=a)
    c.save();rp(c,x-w/2+16,y-h+16,w-32,h-32,min(w,h)*.26);c.clip();el(c,x-w*.22,y-h*.78,w*.20,h*.10,-.3);c.set_source_rgba(1,1,1,.6*a);c.fill();el(c,x+w*.05,y+h*.02,w*.6,h*.22);c.set_source_rgba(1,1,1,.18*a);c.fill();c.restore()
def grape(c,x,y,r,col=LG,num=None,a=1):
    el(c,x,y,r,r*1.12);fs(c,col,lw=max(5,r*.14),a=a);el(c,x-r*.34,y-r*.45,r*.24,r*.16,-.5);c.set_source_rgba(1,1,1,.75*a);c.fill()
    if num:txt(c,str(num),x,y+r*.42,r*1.05,INK,a=a)
def pop(c,x,y,g,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(max(g,.001),max(g,.001))
def pill(c,x,y,w,h,s,z,col,fg,g=1,rot=0):
    if g<=0:return
    pop(c,x,y,g,rot);rr(c,-w/2,-h/2,w,h,h*.32,col);txt(c,s,0,z*.37,z,fg,maxw=w-60);c.restore()
def floor(c,y,col):c.rectangle(-200,y,W+400,H);c.set_source_rgb(*col);c.fill()
def b(t,d,k=.35):return back((t-d)/k) if t>d else 0
def gauge(c,t,sc,mood='smile',col=OR):
    p=eo((t-.35)/.95);x,y,r=540,760,330;v=sc*p
    txt(c,'MY HYPESCORE',540,370,130,INK)
    for i in range(10):
        a0=math.pi*.80+i*math.pi*1.4/10+.03;a1=a0+math.pi*.14-.06
        c.new_path();c.arc(x,y,r,a0,a1);c.set_line_width(86);c.set_source_rgb(*(CR if v>i+.5 else DOR));c.stroke()
    txt(c,str(round(v)),540,840,320,INK,sc=1+.12*math.sin(math.pi*cl((t-1.3)/.3)))
    bot(c,540,1310,.60,30,(0,-.9),.0 if t<1.3 else .15,'open' if t<1.3 else mood,(-200,-240-50*b(t,1.3)),(200,-240-50*b(t,1.3)),.05*W0(t,.6),col=BL,t=t)
def firework(c,x,y,t0,t,col,n=14,R=230):
    u=t-t0
    if not 0<u<1.3:return
    r=R*eo(u/1.0);a=1-cl((u-.5)/.8)
    for k in range(n):
        q=k*2*math.pi/n;c.set_source_rgba(*col,a);c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);c.new_path();c.move_to(x+math.cos(q)*r*.62,y+math.sin(q)*r*.62+60*u*u);c.line_to(x+math.cos(q)*r,y+math.sin(q)*r+60*u*u);c.stroke();c.set_line_cap(C.LINE_CAP_BUTT)
def caps(c,t,s):
    for j in S[s]:
        if not(j['t0']-.05<=t<j['t1']+.14):continue
        w=j['cap'].replace(' million','\u00a0million').split(' ');ln=[len(x)+2+(4 if x[-1] in '.?,!' else 0) for x in w];tot=sum(ln);ch=[];cur=[]
        for i,x in enumerate(w):
            cur.append(i)
            if len(' '.join(w[k] for k in cur))>=15 or x[-1] in '.?!':ch.append(cur);cur=[]
        if cur:ch.append(cur)
        u=(t-j['t0'])/(j['t1']-j['t0'])*tot;ac=0;wi=len(w)-1
        for i,n in enumerate(ln):
            if u<ac+n:wi=i;break
            ac+=n
        k=[q for q in ch if wi in q][0]
        c.select_font_face('Montserrat',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);z=74;c.set_font_size(z)
        ws=[c.text_extents(w[i])[4] for i in k];w0=sum(ws)+22*(len(k)-1)
        if w0>800:z*=800/w0;ws=[q*800/w0 for q in ws];w0=800
        x=540-w0/2;y=1440;rr(c,x-42,y-90,w0+84,134,36,CR);rr(c,x-36,y-84,w0+72,122,32,INK)
        for i,q in zip(k,ws):txt(c,w[i],x,y,z,YE if i==wi else CR,'Montserrat',0);x+=q+22
def run(FN,BG,dark):
    def frame(sf,c,n):
        i=max(k for k in range(len(order)) if bnd[k]<=n);s=order[i];t=n/F;u=t if i==0 else t-st[s]
        c.set_source_rgb(*BG[s]);c.paint();c.save();z=1+.035*cl(u/6);c.translate(540,780);c.scale(z,z);c.translate(-540,-780);FN[s](c,u,S[s]);c.restore();c.new_path()
        if i and u<.3:
            c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(0,0,W,H);c.new_sub_path();c.arc(540,800,1500*(cl(u/.3))**1.6+2,0,2*math.pi);c.set_source_rgb(*BG[order[i-1]]);c.fill();c.restore()
        brand(c,CR if s in dark else INK);caps(c,t,s);sf.flush()
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf)
    if sys.argv[2]=='still':
        ts=[float(x) for x in sys.argv[3:]] or [q for s in order for q in ([S[s][0]['t0']+.45*(S[s][-1]['t1']-S[s][0]['t0']),S[s][-1]['t1']-.05])]
        for k,n in enumerate(ts):frame(sf,c,round(n*F));sf.write_to_png('%s/s_%02d.png'%(V,k))
    else:
        k=int(sys.argv[3])
        for i,s in enumerate(order):
            if i%2!=k:continue
            P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -c:v libx264 -threads 1 -crf 17 -preset veryfast -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {V}/tmp_{s}.mp4',shell=True,stdin=subprocess.PIPE)
            for n in range(bnd[i],bnd[i+1]):frame(sf,c,n);P.stdin.write(bytes(sf.get_data()))
            P.stdin.close();assert P.wait()==0;os.rename(f'{V}/tmp_{s}.mp4',f'{V}/{s}.mp4')
        open(V+'/l.txt','w').write(''.join(f"file '{s}.mp4'\n" for s in order)) if k==0 else 0
