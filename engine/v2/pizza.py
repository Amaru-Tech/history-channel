import sys, math, random, subprocess
sys.argv_saved = sys.argv; sys.argv = ["x", "none"]
from render2 import cairo, W, H, FPS, PAPER, INK, STONE, CORAL, GOLD, clamp, ease, back, seg, mix, text
sys.argv = sys.argv_saved
DUR = 17.0
K = 12  # px per cm
RL, RM = 22.5*K, 15*K
AL, AM = math.pi*22.5**2, math.pi*15**2   # 1590, 707

random.seed(3)
def topping_set(n, rr):
    pts=[]
    while len(pts)<n:
        a=random.uniform(0,2*math.pi); d=math.sqrt(random.uniform(0,1))*rr
        x,y=d*math.cos(a),d*math.sin(a)
        if all((x-px)**2+(y-py)**2>(0.34*rr)**2 for px,py in pts): pts.append((x,y))
    return pts
TOP_L = topping_set(7, 0.70)
TOP_M = [topping_set(5, 0.68), topping_set(5, 0.68)]

def pizza(cr, cx, cy, r, tops, alpha=1.0, s=1.0):
    r*=s
    if r<=0 or alpha<=0.001: return
    cr.set_source_rgba(*GOLD, alpha); cr.arc(cx,cy,r,0,2*math.pi); cr.fill()
    cr.set_source_rgba(*INK, alpha); cr.set_line_width(max(2,r*0.05)); cr.arc(cx,cy,r*0.9,0,2*math.pi); cr.stroke()
    for (x,y) in tops:
        cr.set_source_rgba(*CORAL, alpha); cr.arc(cx+x*r, cy+y*r, r*0.11, 0, 2*math.pi); cr.fill()

def line(cr,x0,y0,x1,y1,col,a,w=6):
    if a<=0.001: return
    cr.set_source_rgba(*col,a); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(x0,y0); cr.line_to(x1,y1); cr.stroke()

def rbar(cr,x,y,w,h,col,a):
    if w<=0 or a<=0.001: return
    r=min(16,w/2,h/2); cr.new_path()
    cr.arc(x+w-r,y+r,r,-math.pi/2,0); cr.arc(x+w-r,y+h-r,r,0,math.pi/2)
    cr.arc(x+r,y+h-r,r,math.pi/2,math.pi); cr.arc(x+r,y+r,r,math.pi,3*math.pi/2); cr.close_path()
    cr.set_source_rgba(*col,a); cr.fill()

LX, LY = W/2, 830
MY = 1330; M1X, M2X = W/2-200, W/2+200

def frame(cr,t):
    cr.set_source_rgb(*PAPER); cr.paint()
    if t < 9.6:
        out = 1-seg(t,9.0,9.5)
        a=seg(t,0,0.6)*out
        text(cr,"One large",W/2,330,104,INK,a)
        text(cr,"or two mediums?",W/2,430,64,STONE,seg(t,0.3,0.9)*out,False)
        pizza(cr,LX,LY,RL,TOP_L,out,seg(t,0.5,1.2,back))
        pizza(cr,M1X,MY,RM,TOP_M[0],out,seg(t,1.0,1.6,back))
        pizza(cr,M2X,MY,RM,TOP_M[1],out,seg(t,1.2,1.8,back))
        # diameters
        d1=seg(t,3.0,3.8); d2=seg(t,3.8,4.6)
        line(cr,LX-RL,LY,LX-RL+2*RL*d1,LY,INK,out*(d1>0))
        text(cr,"45 cm",LX,LY-RL-30,64,INK,seg(t,3.5,3.9)*out)
        for mx in (M1X,M2X):
            line(cr,mx-RM,MY,mx-RM+2*RM*d2,MY,INK,out*(d2>0))
        text(cr,"30 cm",M1X,MY+RM+80,56,INK,seg(t,4.3,4.7)*out)
        text(cr,"30 cm",M2X,MY+RM+80,56,INK,seg(t,4.3,4.7)*out)
        q=seg(t,5.0,5.5)*(1-seg(t,7.3,7.6))
        text(cr,"30 + 30 = 60 cm",W/2,1720,76,INK,q)
        text(cr,"Two mediums win?",W/2,1810,60,CORAL,seg(t,6.2,6.6)*(1-seg(t,7.3,7.6)))
        q2=seg(t,7.6,8.0)*out
        text(cr,"Wrong answer.",W/2,1720,76,INK,q2)
        text(cr,"You eat area, not width.",W/2,1810,60,CORAL,q2,False)
        if t < 9.5: return

    # area scene
    fe=1-seg(t,16.5,17.0)
    t=t-1.7
    a=seg(t,7.8,8.3)*fe
    text(cr,"Area = π × r²",W/2,420,100,INK,a)
    X0, BH, MAXW = 260, 110, 740
    sc = MAXW/AL
    y1, y2 = 820, 1180
    # icons
    pizza(cr,150,y1+BH/2,RL*0.30,TOP_L,fe,seg(t,8.0,8.5,back))
    pizza(cr,112,y2+BH/2,RM*0.30,TOP_M[0],fe,seg(t,8.1,8.6,back))
    pizza(cr,186,y2+BH/2,RM*0.30,TOP_M[1],fe,seg(t,8.2,8.7,back))
    g1=seg(t,8.6,9.8)
    rbar(cr,X0,y1,AL*sc*g1,BH,INK,fe)
    text(cr,f"{AL*g1:,.0f} cm²",X0,y1-30,60,INK,seg(t,8.6,8.9)*fe,True,"left")
    # mediums as two stacked blocks
    g2a=seg(t,9.6,10.4); g2b=seg(t,10.4,11.2)
    rbar(cr,X0,y2,AM*sc*g2a,BH,INK,fe)
    rbar(cr,X0+AM*sc+6,y2,(AM*sc-6)*g2b,BH,INK,fe)
    text(cr,f"{AM*g2a+AM*g2b:,.0f} cm²",X0,y2-30,60,INK,seg(t,9.6,9.9)*fe,True,"left")
    # difference highlight
    dshow=seg(t,11.6,12.2)
    if dshow>0:
        xs=X0+2*AM*sc
        rbar(cr,xs,y1,(AL-2*AM)*sc*dshow,BH,CORAL,fe)
        cr.set_source_rgba(*STONE,0.8*fe); cr.set_line_width(3); cr.set_dash([12,10])
        cr.move_to(xs,y1-10); cr.line_to(xs,y2+BH+10); cr.stroke(); cr.set_dash([])
    r1=seg(t,12.2,12.7)*fe
    text(cr,"+177 cm² more pizza",W/2,1520,72,CORAL,r1)
    r2=seg(t,12.9,13.4)*fe
    text(cr,"One large wins by 12%",W/2,1640,64,INK,r2,False)
    r3=seg(t,13.5,13.9)*fe
    text(cr,"Double the radius, 4× the pizza",W/2,1760,48,STONE,r3,False)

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
