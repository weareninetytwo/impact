#!/usr/bin/env python3
"""Generates a lace-doily SVG (white lace with punched holes), used as the brand's signature motif."""
import math
C=500; R=468; N=44
def pt(r,a): return (C+r*math.cos(a), C+r*math.sin(a))
# scalloped outer edge
d=[]
for i in range(N):
    a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
    x0,y0=pt(R,a0); x1,y1=pt(R,a1)
    chord=math.hypot(x1-x0,y1-y0); rr=chord*0.54
    d.append(("M" if i==0 else "L")+f"{x0:.1f},{y0:.1f} A{rr:.1f},{rr:.1f} 0 0 1 {x1:.1f},{y1:.1f}")
d.append("Z")
def circ(cx,cy,r): return f"M{cx-r:.1f},{cy:.1f} a{r},{r} 0 1 0 {2*r},0 a{r},{r} 0 1 0 {-2*r},0Z"
def ring(r,n,rad,off=0):
    return "".join(circ(*pt(r,2*math.pi*(i+off)/n),rad) for i in range(n))
def petal(r,n,rx,ry,off=0):
    out=""
    for i in range(n):
        a=2*math.pi*(i+off)/n; cx,cy=pt(r,a); deg=math.degrees(a)
        # ellipse rotated via 4 bezier points
        ca,sa=math.cos(a),math.sin(a)
        def p(u,v): return (cx+u*ca-v*sa, cy+u*sa+v*ca)
        k=0.5523
        pts=[p(rx,0),p(0,ry),p(-rx,0),p(0,-ry)]
        c=[(p(rx,k*ry),p(k*rx,ry)),(p(-k*rx,ry),p(-rx,k*ry)),(p(-rx,-k*ry),p(-k*rx,-ry)),(p(k*rx,-ry),p(rx,-k*ry))]
        s=f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
        for j in range(4):
            e=pts[(j+1)%4]; s+=f"C{c[j][0][0]:.1f},{c[j][0][1]:.1f} {c[j][1][0]:.1f},{c[j][1][1]:.1f} {e[0]:.1f},{e[1]:.1f}"
        out+=s+"Z"
    return out
holes=[
 ring(455,N*2,4.2,0.25),          # fine eyelets near the edge
 ring(428,N,9),                   # scallop-echo dots
 ring(400,N,4.5,0.5),
 circ(C,C,372)+circ(C,C,369),     # thin slit ring
 petal(335,22,30,11),             # petal ring
 ring(292,44,5),
 circ(C,C,262)+circ(C,C,259),
 petal(228,16,24,9,0.5),
 ring(190,32,4),
]
path=" ".join(d)+" "+"".join(holes)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" aria-hidden="true"><path fill="#fff" fill-rule="evenodd" d="{path}"/></svg>'
import sys; open(sys.argv[1],'w').write(svg); print(len(svg))
