import cairocffi as cairo, subprocess, sys, math, random

W, H, FPS, DUR = 1080, 1920, 30, 15.0

def hx(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
# Channel palette
PAPER = hx("#F5F3EE")   # background
INK   = hx("#1C1C1C")   # main text and shapes
STONE = hx("#9E9C94")   # secondary text, ghosts, guides
CORAL = hx("#E4572E")   # the key idea / maths accent
TEAL  = hx("#2A9D8F")   # statistics accent
INDIGO= hx("#3D5A80")   # physics accent
GOLD  = hx("#E9C46A")   # highlight
FONT = "Inter"

def clamp(x): return max(0.0, min(1.0, x))
def ease(x):
    x = clamp(x); return 4*x*x*x if x < 0.5 else 1-(-2*x+2)**3/2
def back(x):
    x = clamp(x); c1=1.70158; c3=c1+1
    return 1 + c3*(x-1)**3 + c1*(x-1)**2
def seg(t,a,b,f=ease): return f((t-a)/(b-a))
def mix(a,b,k): return tuple(a[i]+(b[i]-a[i])*k for i in range(3))

def text(cr,s,x,y,size,color,alpha=1.0,bold=True,align="center"):
    if alpha<=0.001: return
    cr.select_font_face(FONT,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size)
    xb,yb,w,h,_,_=cr.text_extents(s)
    x0 = x-w/2-xb if align=="center" else (x-xb if align=="left" else x-w-xb)
    cr.set_source_rgba(*color,alpha); cr.move_to(x0,y); cr.show_text(s)

def pie(cr,cx,cy,r,frac,col_fill,col_rest,alpha=1.0,start=-math.pi/2):
    if alpha<=0.001 or r<=0: return
    cr.set_source_rgba(*col_rest,alpha); cr.arc(cx,cy,r,0,2*math.pi); cr.fill()
    if frac>0:
        cr.set_source_rgba(*col_fill,alpha); cr.move_to(cx,cy)
        cr.arc(cx,cy,r,start,start+2*math.pi*frac); cr.close_path(); cr.fill()

def dot(cr,x,y,r,col,alpha=1.0):
    if alpha<=0.001 or r<=0: return
    cr.set_source_rgba(*col,alpha); cr.arc(x,y,r,0,2*math.pi); cr.fill()

# ball grid: 10x10, each dot = 1 euro
random.seed(7)
GX, GY, SP, R = W/2-270, 820, 60, 21
balls=[]
for row in range(10):
    for col in range(10):
        if row>=5: grp=1          # dropped by first 50%
        elif col>=5: grp=2        # dropped by second 50%
        else: grp=0               # what you pay
        balls.append(dict(x=GX+col*SP, y=GY+row*SP, grp=grp, d=random.uniform(0,0.5), pop=(row+col)*0.025))

def frame(cr,t):
    cr.set_source_rgb(*PAPER); cr.paint()

    # Scene 1: title with two half pies
    if t<3.7:
        out=1-seg(t,3.1,3.6)
        a=seg(t,0,0.6)*out
        text(cr,"50% off",W/2,560+(1-seg(t,0,0.6))*40,130,INK,a)
        text(cr,"+ another 50% off",W/2,670+(1-seg(t,0,0.6))*40,64,STONE,seg(t,0.3,0.9)*out,False)
        s=seg(t,0.6,1.3,back)
        sl=(1-seg(t,0.6,1.3))*500
        spin=seg(t,0.6,1.5)
        pie(cr,W/2-200-sl,960,130*s,0.5*spin,CORAL,INK,out)
        text(cr,"+",W/2,1000,110,STONE,seg(t,1.0,1.4)*out)
        pie(cr,W/2+200+sl,960,130*s,0.5*spin,CORAL,INK,out)
        k=seg(t,1.9,2.4,back)
        cr.save(); cr.translate(W/2,1300); cr.scale(0.6+0.4*k,0.6+0.4*k)
        text(cr,"= free?",0,0,140,CORAL,clamp(k)*out)
        cr.restore()
        return

    # Scenes 2-3: 100 dots
    if t<10.6:
        f1=seg(t,5.0,6.0); f2=seg(t,8.0,9.0)
        price=100-50*f1-25*f2
        a_in=seg(t,3.6,4.1)
        text(cr,"Price",GX-R,520,52,STONE,a_in,False,"left")
        text(cr,f"€{price:.0f}",GX-R,680,150,INK,a_in,True,"left")
        text(cr,"1 dot = €1",GX+9*SP+R,680,44,STONE,seg(t,4.0,4.4)*(1-seg(t,6.4,6.8)),False,"right")
        # labels
        l1=seg(t,4.5,4.9)*(1-seg(t,6.7,7.1))
        text(cr,"−50%",W/2,1530,120,CORAL,l1)
        text(cr,"of €100 = €50",W/2,1615,52,STONE,l1,False)
        l2=seg(t,7.0,7.4)*(1-seg(t,10.0,10.4))
        text(cr,"−50% again",W/2,1530,120,CORAL,l2)
        text(cr,"of €50, not €100 = €25",W/2,1615,52,STONE,l2,False)
        # converge to pie
        conv=seg(t,9.6,10.5)
        for b in balls:
            pop=seg(t,3.7+b['pop'],4.1+b['pop'],back)
            x,y,col,al=b['x'],b['y'],INK,1.0
            if b['grp'] in (1,2):
                tw = 4.6 if b['grp']==1 else 7.6       # turn coral
                td = (5.0 if b['grp']==1 else 8.0)+b['d']  # start fall
                col=mix(INK,CORAL,seg(t,tw,tw+0.4))
                if t>td:
                    dt=t-td; y+=0.5*2600*dt*dt; x+=(b['x']-W/2)*0.4*dt
                    al=clamp(1-dt/0.6)
            else:
                # remaining dots fly to centre of the final pie
                x=x+(W/2-x)*conv; y=y+(1000-y)*conv
                al=1-seg(t,10.2,10.5)
            dot(cr,x,y,R*pop,col,al)
        if t<10.2: return

    # Scene 4: pie result
    fe=1-seg(t,14.5,15.0)
    g=seg(t,10.2,10.8,back)
    sweep=seg(t,10.9,11.9)
    cx,cy,r=W/2,1000,300*g
    if r>0:
        cr.set_source_rgba(*INK,fe); cr.arc(cx,cy,r,0,2*math.pi); cr.fill()
        # saved 75% sweeps in coral from 12 o'clock, clockwise, after the 25% slice
        st=-math.pi/2+2*math.pi*0.25
        if sweep>0:
            cr.set_source_rgba(*CORAL,fe); cr.move_to(cx,cy)
            cr.arc(cx,cy,r,st,st+2*math.pi*0.75*sweep); cr.close_path(); cr.fill()
        # gap lines
        cr.set_source_rgba(*PAPER,fe); cr.set_line_width(8)
        for ang in (-math.pi/2, st):
            cr.move_to(cx,cy); cr.line_to(cx+r*math.cos(ang),cy+r*math.sin(ang)); cr.stroke()
    la=seg(t,11.4,11.9)*fe
    text(cr,"€25",cx+150,cy-90,64,PAPER,la)
    text(cr,"€75",cx-110,cy+90,80,PAPER,seg(t,11.9,12.3)*fe)
    a1=seg(t,10.4,10.9)*fe
    text(cr,"You pay €25",W/2,560,96,INK,a1)
    a2=seg(t,12.3,12.8)*fe
    text(cr,"Real discount",W/2,1450,60,STONE,a2,False)
    text(cr,"75%",W/2,1600,160,CORAL,a2)
    a3=seg(t,13.2,13.6)*fe
    text(cr,"not 100%",W/2,1700,64,INK,a3,False)

def main(out,stills=None):
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); cr=cairo.Context(surf)
    if stills:
        for s in stills: frame(cr,s); surf.write_to_png(f"/home/claude/still_{s}.png")
        return
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}",
        "-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",
        "-movflags","+faststart",out],stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)):
        frame(cr,i/FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); sys.exit(p.wait())

if __name__=="__main__":
    if sys.argv[1]=="stills": main(None,[float(x) for x in sys.argv[2:]])
    else: main(sys.argv[1])
