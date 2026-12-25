import json,math
from shapely.geometry import shape,Polygon,LineString,box,MultiPolygon
from shapely.ops import unary_union,transform
from shapely import make_valid
import pyproj
def _parts(g):
    if g.geom_type=='Polygon': yield g
    elif hasattr(g,'geoms'):
        for q in g.geoms: yield from _parts(q)
_L=json.load(open('land.json'))
LAND=unary_union([make_valid(p) for f in _L.get('features',[_L]) for p in _parts(shape(f['geometry'])) if not(p.bounds[2]-p.bounds[0]>300 and p.bounds[3]-p.bounds[1]<12)])
RIV=[f for f in json.load(open('rivers.json'))['features']]
CTRY={f['properties']['name']:make_valid(shape(f['geometry'])) for f in json.load(open('countries.json'))['features']}
WALL=[(98.2,39.8),(100.5,39),(102.6,38.4),(104.5,37.4),(106.5,38.2),(107.5,37.7),(109.8,38.4),(111.2,39.4),(113,40.2),(115,40.6),(116.5,40.6),(118.5,40.4),(119.8,40)]
class Map:
    """ext: (lon0,lat0,lon1,lat1) 以中央線決定範圍"""
    def __init__(s,id,ext,w=960,h=None,proj=None,title='',tol=.9):
        s.id=id;s.W=w;lon0,lat0,lon1,lat1=ext;s.title=title
        proj=proj or f"+proj=lcc +lat_1={lat0+(lat1-lat0)*.2} +lat_2={lat1-(lat1-lat0)*.2} +lat_0={(lat0+lat1)/2} +lon_0={(lon0+lon1)/2} +R=6371000"
        s.tr=pyproj.Transformer.from_crs('+proj=longlat +R=6371000',proj,always_xy=True)
        ys=(lat0,lat1);cx=(lon0+lon1)/2;cy=(lat0+lat1)/2
        x0=s.tr.transform(lon0,cy)[0];x1=s.tr.transform(lon1,cy)[0];y0=s.tr.transform(cx,lat0)[1];y1=s.tr.transform(cx,lat1)[1]
        s.k=w/(x1-x0);s.ox=x0;s.oy=y1;s.H=h or round((y1-y0)*s.k)
        if h: s.oy-=((y1-y0)-h/s.k)/2
        s.frame=box(-6,-6,w+6,s.H+6);s.ext=ext
        m=25;s.geo=box(max(-180,lon0-m),max(-85,lat0-m),min(180,lon1+m),min(85,lat1+m))
        if lon1>180-0: s.geo=box(-180,-60,180,75)
        s.tol=tol;s.layers=[];s.top=[]
        s.landg=s.P(LAND)
        s.land=s.d(s.landg)
        s.warn=[]
    def pt(s,lon,lat):
        x,y=s.tr.transform(lon,lat);return ((x-s.ox)*s.k,(s.oy-y)*s.k)
    def P(s,g):
        g=g.intersection(s.geo)
        if g.is_empty:return g
        g=g.segmentize(2) if hasattr(g,'segmentize') else g
        def f(x,y):
            X,Y=s.tr.transform(x,y);return ([(a-s.ox)*s.k for a in X],[(s.oy-b)*s.k for b in Y])
        g=make_valid(transform(f,g)).intersection(s.frame)
        return g
    def d(s,g,close=True,tol=None):
        g=g.simplify(tol or s.tol)
        out=[]
        def polys(g):
            if g.geom_type=='Polygon':
                if g.area>7: yield g
            elif hasattr(g,'geoms'):
                for q in g.geoms: yield from polys(q)
        def lines(g):
            if g.geom_type in('LineString','LinearRing'): yield g
            elif hasattr(g,'geoms'):
                for q in g.geoms: yield from lines(q)
        n=lambda v:str(round(v))
        def pts(c):
            c=[(round(x),round(y)) for x,y in c];r=[c[0]]
            for p in c[1:]:
                if p!=r[-1]: r.append(p)
            o=f'M{r[0][0]} {r[0][1]}l';prev=r[0];o2=[]
            for p in r[1:]:
                o2.append(f'{p[0]-prev[0]} {p[1]-prev[1]}');prev=p
            return o+' '.join(o2).replace(' -','-')
        if close:
            for q in polys(g):
                out.append(pts(q.exterior.coords[:-1])+'z')
                for i in q.interiors:
                    if Polygon(i).area>12: out.append(pts(i.coords[:-1])+'z')
        else:
            for q in lines(g):
                if q.length>4: out.append(pts(q.coords))
        return ''.join(out)
    def rivers(s,names=('Huang','Chang Jiang','Yangtze','Jinsha','Tongtian')):
        g=unary_union([shape(f['geometry']) for f in RIV if f['properties']['name'] in names])
        s.layers.append(f'<path class="riv" d="{s.d(s.P(g),False)}"/>');return s
    def wall(s,pts=WALL):
        s.layers.append(f'<path class="wall" d="{s.d(s.P(LineString(pts)),False)}"/>');return s
    def region(s,pts,c,extra='',clip=True,g=None,sub=None):
        """pts: list of lon/lat；c: a..e 樣式"""
        G=s.P(g if g is not None else make_valid(Polygon(pts)))
        if g is None: G=G.buffer(9).buffer(-18).buffer(9)
        if clip and g is None: G=G.intersection(s.landg)
        if sub is not None: G=G.difference(sub)
        s.layers.append(f'<path class="r {c}" {extra} d="{s.d(G)}"/>');return G
    def raw(s,x): s.layers.append(x);return s
    def path(s,pts,c='land',curve=True,arrow=True,g=None):
        q=[s.pt(*p) for p in pts]
        if curve and len(q)>2:
            o=f'M{q[0][0]:.0f} {q[0][1]:.0f}'
            for i in range(len(q)-1):
                p0=q[max(i-1,0)];p1=q[i];p2=q[i+1];p3=q[min(i+2,len(q)-1)]
                c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6);c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
                o+=f'C{c1[0]:.0f} {c1[1]:.0f} {c2[0]:.0f} {c2[1]:.0f} {p2[0]:.0f} {p2[1]:.0f}'
        elif curve and len(q)==2:
            (x1,y1),(x2,y2)=q;mx=(x1+x2)/2+(y2-y1)*.14;my=(y1+y2)/2-(x2-x1)*.14
            o=f'M{x1:.0f} {y1:.0f}Q{mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}'
        else: o='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in q)
        s.top.append(f'<path class="way {c}" d="{o}"'+(' marker-end="url(#ah)"' if arrow else '')+'/>');return s
    def city(s,name,lon,lat,k='c',dx=11,dy=6,a='start',c=''):
        x,y=s.pt(lon,lat)
        if k=='cap': m=f'<circle class="cap" cx="{x:.0f}" cy="{y:.0f}" r="8"/><circle class="capi" cx="{x:.0f}" cy="{y:.0f}" r="3.5"/>'
        elif k=='x': m=f'<path class="bat" d="M{x-7:.0f} {y-7:.0f}l14 14m0-14l-14 14"/>'
        elif k=='n': m=''
        else: m=f'<circle class="dot {k if k!="c" else ""}" cx="{x:.0f}" cy="{y:.0f}" r="5.5"/>'
        s.top.append(f'<g class="{c}">{m}'+(f'<text class="pl" x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{a}">{name}</text>' if name else '')+'</g>');return s
    def label(s,t,lon,lat,c='rg',a='middle',rot=0,g=''):
        x,y=s.pt(lon,lat);L=t.split('|')
        ts=''.join(f'<tspan x="{x:.0f}"'+(f' dy="1.15em"' if i else '')+f'{" class=yr" if i else ""}>{q}</tspan>' for i,q in enumerate(L)) if len(L)>1 else t
        s.top.append(f'<text class="{c} {g}" x="{x:.0f}" y="{y:.0f}" text-anchor="{a}"'+(f' transform="rotate({rot} {x:.0f} {y:.0f})"' if rot else '')+f'>{ts}</text>');return s
    def svg(s):
        return (f'<svg class="map" id="m-{s.id}" viewBox="0 0 {s.W} {s.H}" role="img" aria-label="{s.title}"><path class="ld" d="{s.land}"/>'+''.join(s.layers)+f'<path class="coast" d="{s.land}"/>'+''.join(s.top)+'</svg>')
    def save(s):
        t=s.svg();open(f'out/{s.id}.svg','w').write(t);print(s.id,s.W,s.H,len(t)//1024,'KB');return t
