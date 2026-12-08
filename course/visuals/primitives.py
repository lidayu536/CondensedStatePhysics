"""Small standard-library SVG vocabulary; no IDs or external resources."""
from html import escape
from math import cos,sin,pi,hypot

INK='#17324d';BLUE='#286aa8';GREEN='#14776a';RED='#c24630';MUTED='#566c7e';LINE='#c7d3df';PALE='#edf3f8'

class Canvas:
    def __init__(self,title,desc):
        self.title=title;self.desc=desc;self.parts=[]
        self.rect(0,0,720,380,'#ffffff')
    def raw(self,s):self.parts.append(s)
    def line(self,x1,y1,x2,y2,color=INK,width=3,dash=''):
        self.raw(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{color}" stroke-width="{width:g}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def rect(self,x,y,w,h,fill='none',stroke='none',radius=0,dash=''):
        self.raw(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{radius:g}" fill="{fill}" stroke="{stroke}" stroke-width="2"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def circle(self,x,y,r=10,fill=BLUE,stroke='none',width=2):
        self.raw(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}"/>')
    def ellipse(self,x,y,rx,ry,fill='none',stroke=LINE,dash=''):
        self.raw(f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx:g}" ry="{ry:g}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def text(self,x,y,s,color=INK,size=21,anchor='middle',note=False,weight='normal'):
        self.raw(f'<text x="{x:g}" y="{y:g}" fill="{color}" font-size="{size:g}" text-anchor="{anchor}" dominant-baseline="middle" font-weight="{weight}"'+(' class="diagram-note"' if note else '')+'>'+escape(s)+'</text>')
    def arrow(self,x1,y1,x2,y2,color=INK,width=3):
        self.line(x1,y1,x2,y2,color,width)
        dx=x2-x1;dy=y2-y1;l=hypot(dx,dy)
        if not l:return
        ux,uy=dx/l,dy/l;ax=x2-11*ux;ay=y2-11*uy
        pts=f'{x2:g},{y2:g} {ax+5*uy:g},{ay-5*ux:g} {ax-5*uy:g},{ay+5*ux:g}'
        self.raw(f'<polygon points="{pts}" fill="{color}"/>')
    def path(self,d,color=BLUE,width=3,fill='none',dash=''):
        self.raw(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width:g}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def spin(self,x,y,angle=pi/2,color=BLUE,length=40):
        dx=cos(angle)*length/2;dy=-sin(angle)*length/2
        self.arrow(x-dx,y-dy,x+dx,y+dy,color,3)
    def site(self,x,y,label='',fill=BLUE,r=12):
        self.circle(x,y,r,fill)
        if label:self.text(x,y+32,label,size=20)
    def bracket(self,x1,x2,y,label):
        self.line(x1,y,x2,y,MUTED,2);self.line(x1,y-7,x1,y+7,MUTED,2);self.line(x2,y-7,x2,y+7,MUTED,2)
        self.text((x1+x2)/2,y+26,label,MUTED,20)
    def note(self,s,y=348):self.text(360,y,s,GREEN,20,note=True)
    def heading(self,x,y,s):self.text(x,y,s,INK,22,weight='600')
    def svg(self):
        return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 380" width="720" height="380" role="img" aria-label="'+escape(self.title,quote=True)+'" font-family="Microsoft YaHei, Noto Sans CJK SC, sans-serif"><title>'+escape(self.title)+'</title><desc>'+escape(self.desc)+'</desc>'+''.join(self.parts)+'</svg>\n'

def chain(c,xs,y,labels=(),weak=False):
    for j in range(len(xs)-1):
        c.line(xs[j],y,xs[j+1],y,GREEN if j%2==0 else RED,2 if weak and j%2==0 else 6)
    for j,x in enumerate(xs):c.site(x,y,labels[j] if labels else '',BLUE if j%2==0 else RED)

def vortex(c,cx,cy,q,r=90):
    c.circle(cx,cy,r,'none',LINE)
    for j in range(8):
        phi=2*pi*j/8
        c.spin(cx+r*cos(phi),cy-r*sin(phi),q*phi+pi/2,GREEN if q>0 else RED,33)
    c.circle(cx,cy,10,fill='#ffffff',stroke=INK)
    c.text(cx,cy+137,'q=+1' if q>0 else 'q=−1',size=22)
