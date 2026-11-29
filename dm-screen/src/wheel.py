"""Generates the Calendar of Harptos wheel as inline SVG (units = points)."""
import math

MONTHS = ["Hammer","Alturiak","Ches","Tarsakh","Mirtul","Kythorn","Flamerule",
          "Eleasis","Eleint","Marpenoth","Uktar","Nightal"]
FEST_AFTER = {0:"Midwinter",3:"Greengrass",6:"Midsummer",8:"Highharvestide",10:"Feast of the Moon"}
FW = 5      # angular units given to a festival wedge (a month = 30)
SEASONS = [("Winter",11,1),("Spring",2,4),("Summer",5,7),("Autumn",8,10)]  # month index ranges
MARKERS = [(2,19),(5,20),(8,21),(11,20)]  # equinox / solstice (month, day)

segs=[]; u=0
for i,m in enumerate(MONTHS):
    segs.append(("m",m,i,u,u+30)); u+=30
    if i in FEST_AFTER:
        segs.append(("f",FEST_AFTER[i],i,u,u+FW)); u+=FW
TOTAL=u
OFF = -90 - (30/TOTAL*360)/2   # centre Hammer at the top

def ang(x): return math.radians(OFF + x/TOTAL*360)
def pt(r,a): return (r*math.cos(a), r*math.sin(a))
def f(v): return f"{v:.2f}"

def wedge(r1,r2,a1,a2):
    x1,y1=pt(r2,a1); x2,y2=pt(r2,a2); x3,y3=pt(r1,a2); x4,y4=pt(r1,a1)
    large=1 if (a2-a1)>math.pi else 0
    return (f"M{f(x1)},{f(y1)} A{r2},{r2} 0 {large} 1 {f(x2)},{f(y2)} "
            f"L{f(x3)},{f(y3)} A{r1},{r1} 0 {large} 0 {f(x4)},{f(y4)} Z")

defs=[]; body=[]
pid=0
def arc_text(text,r,a1,a2,cls,size_shift=0.33,length=None):
    """Text centred along an arc; flips on the lower half so it reads upright."""
    global pid; pid+=1
    mid=(a1+a2)/2
    lower = math.sin(mid) > 0.25
    if lower:
        rr = r + size_shift*0  # baseline on inside for flipped text
        x1,y1=pt(rr,a2); x2,y2=pt(rr,a1)
        d=f"M{f(x1)},{f(y1)} A{rr},{rr} 0 0 0 {f(x2)},{f(y2)}"
    else:
        x1,y1=pt(r,a1); x2,y2=pt(r,a2)
        d=f"M{f(x1)},{f(y1)} A{r},{r} 0 0 1 {f(x2)},{f(y2)}"
    defs.append(f'<path id="p{pid}" d="{d}" fill="none"/>')
    body.append(f'<text class="{cls}" dominant-baseline="central"><textPath href="#p{pid}" startOffset="50%" text-anchor="middle"{f' textLength="{length}" lengthAdjust="spacingAndGlyphs"' if length else ''}>{text}</textPath></text>')

R_OUT=123; R_M=100; R_T=88; R_S=66; R_C=65
# season band
season_fill={"Winter":"#cfd6d8","Spring":"#d6dcb4","Summer":"#ecd59a","Autumn":"#dfb48c"}
for name,a,b in SEASONS:
    s=[x for x in segs if x[0]=="m" and x[2]==a][0][3]
    e=[x for x in segs if x[0]=="m" and x[2]==b][0][4]
    if b<a: e+=TOTAL
    # include the festival that follows the last month of the season if it sits inside the arc
    body.append(f'<path d="{wedge(R_S,R_T,ang(s),ang(e))}" fill="{season_fill[name]}" stroke="#58180d" stroke-width="0.6"/>')
    arc_text(name.upper(),(R_S+R_T)/2,ang(s),ang(e),"w-season")
# month + festival bands
for kind,name,i,s,e in segs:
    if kind=="m":
        body.append(f'<path d="{wedge(R_T,R_OUT,ang(s),ang(e))}" fill="{"#f4ecd6" if i%2 else "#ece0bf"}" stroke="#58180d" stroke-width="0.6"/>')
        arc_text(name,(R_M+R_OUT)/2,ang(s-3),ang(e+3),"w-month",length=46 if name in ("Marpenoth","Flamerule") else None)
        # tenday ticks in the inner band
        for t in (10,20):
            a=ang(s+t); x1,y1=pt(R_T,a); x2,y2=pt(R_M,a)
            body.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="#58180d" stroke-width="0.5"/>')
        for k,lab in enumerate(("i","ii","iii")):
            a=ang(s+5+10*k); x,y=pt((R_T+R_M)/2,a)
            body.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.3" fill="#9c7a3c"/>')
    else:
        body.append(f'<path d="{wedge(R_T,R_OUT+4,ang(s),ang(e))}" fill="#7a200d" stroke="#3d0f06" stroke-width="0.6"/>')
        x,y=pt((R_M+R_OUT)/2+2,ang((s+e)/2))
        body.append(f'<text x="{f(x)}" y="{f(y)}" class="w-star" text-anchor="middle" dominant-baseline="central">✦</text>')
# inner divider circle for tenday band
body.append(f'<circle r="{R_M}" fill="none" stroke="#58180d" stroke-width="0.5"/>')
# festival labels outside the wheel
for kind,name,i,s,e in segs:
    if kind=="f":
        label = "Midsummer · Shieldmeet*" if name=="Midsummer" else name
        span=60
        arc_text(label,R_OUT+10,ang((s+e)/2-span),ang((s+e)/2+span),"w-fest")
# equinox / solstice markers
for mi,d in MARKERS:
    s=[x for x in segs if x[0]=="m" and x[2]==mi][0][3]
    a=ang(s+d-0.5); x,y=pt(R_T,a)
    body.append(f'<g transform="translate({f(x)},{f(y)}) rotate({f(math.degrees(a)+45)})"><rect x="-3.2" y="-3.2" width="6.4" height="6.4" fill="#c9ad6a" stroke="#58180d" stroke-width="0.7"/></g>')
# outer rings
body.append(f'<circle r="{R_OUT}" fill="none" stroke="#58180d" stroke-width="1.4"/>')
body.append(f'<circle r="{R_OUT+2.2}" fill="none" stroke="#c9ad6a" stroke-width="0.8"/>')
# centre: Selune
body.append(f'<circle r="{R_C-1}" fill="#f4ecd6" stroke="#58180d" stroke-width="1"/>')
body.append(f'<circle r="{R_C-4}" fill="none" stroke="#c9ad6a" stroke-width="0.6"/>')
body.append('<circle cx="0" cy="-14" r="15" fill="#fbf6e8" stroke="#58180d" stroke-width="0.8"/>'
            '<circle cx="-5" cy="-18" r="3" fill="#e6dcc0"/><circle cx="5" cy="-10" r="2.2" fill="#e6dcc0"/><circle cx="4" cy="-21" r="1.5" fill="#e6dcc0"/>')
for k in range(7):
    a=math.radians(200+k*9); x,y=pt(24,a); x,y=x+8,y-2
    body.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{1.2 if k%2 else 0.8}" fill="#9c7a3c"/>')
body.append('<text x="0" y="13" class="w-c1" text-anchor="middle">Selûne</text>')
body.append('<text x="0" y="26" class="w-c2" text-anchor="middle">& her Tears</text>')

def svg(width_in=3.85):
    w=width_in*72; h=w
    return (f'<svg class="wheel" xmlns="http://www.w3.org/2000/svg" width="{width_in}in" height="{width_in}in" '
            f'viewBox="{-w/2:.1f} {-h/2:.1f} {w:.1f} {h:.1f}"><defs>{"".join(defs)}</defs>{"".join(body)}</svg>')

if __name__=="__main__":
    print(svg())
