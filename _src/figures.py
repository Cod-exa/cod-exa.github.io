"""Sitedeki matematik şekilleri. Hepsi hesaplanarak çizilir."""
from math import cosh,cos,sin,pi,sqrt
def svg(w,h,b,label,k='',d=''): return f'<svg class="fig" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" data-fig="{k}"{d}>{b}</svg>'
L=lambda a,b,c='':f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"{c and f" class={chr(34)}{c}{chr(34)}"}/>'
C=lambda p,r,c='':f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}"{c and f" class={chr(34)}{c}{chr(34)}"}/>'
def tour():
    """8×8 kapalı at turu: Warnsdorff + geri izleme."""
    import sys; sys.setrecursionlimit(9999); M=[(1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)]
    nb=lambda c,s:[(c[0]+a,c[1]+b) for a,b in M if 0<=c[0]+a<8 and 0<=c[1]+b<8 and (c[0]+a,c[1]+b) not in s]
    import random
    for seed in range(5000):
        R=random.Random(seed); p=[(R.randrange(8),R.randrange(8))]; s=set(p)
        while len(p)<64:
            n=nb(p[-1],s)
            if not n: break
            R.shuffle(n); q=min(n,key=lambda c:len(nb(c,s|{c}))); p.append(q); s.add(q)
        if len(p)==64 and (abs(p[0][0]-p[-1][0]),abs(p[0][1]-p[-1][1])) in((1,2),(2,1)): return [x*8+y for x,y in p]
def hanoi(n=5):
    """Hanoi Kulesi durum ağı: her nokta bir diziliş, her çizgi geçerli bir hamle."""
    from itertools import product
    S=list(product(range(3),repeat=n)); A=[(300,20),(20,505),(580,505)]
    def pos(s):
        # köşe seçimi: diskler büyükten küçüğe; kalan yerleşim her düzeyde yansır
        perm=[0,1,2]; x=y=0; w=.5
        for d in reversed(s):
            i=perm.index(d); x+=A[i][0]*w; y+=A[i][1]*w; w/=2
            o=[k for k in range(3) if k!=i]; perm[o[0]],perm[o[1]]=perm[o[1]],perm[o[0]]
        c=(sum(a[0] for a in A)/3,sum(a[1] for a in A)/3); return (x+c[0]*2*w,y+c[1]*2*w)
    P={s:pos(s) for s in S}; b='';E=0
    for s in S:
        top={}
        for i,pg in enumerate(s): top.setdefault(pg,i)
        for a,i in top.items():
            for t in range(3):
                if t!=a and top.get(t,99)>i:
                    q=s[:i]+(t,)+s[i+1:]
                    if s<q: b+=L(P[s],P[q],'thin');E+=1
    path=[];
    def mv(k,a,c,st):
        if k==0: return
        o=3-a-c; mv(k-1,a,o,st); st[k-1]=c; path.append(tuple(st)); mv(k-1,o,c,st)
    st=[0]*n; path.append(tuple(st)); mv(n,0,1,st); assert len(path)==2**n and E==(3**(n+1)-3)//2
    b+='<polyline class="hot" points="'+' '.join(f'{P[s][0]:.1f},{P[s][1]:.1f}' for s in path)+'"/>'+C(P[path[0]],11,'dot')+C(P[path[-1]],11,'dot')+C(P[path[-1]],15,'dot ball')
    return svg(600,525,b,'Every position of a five-disk Hanoi Tower, with the shortest solution of 31 moves drawn in','hanoi')
def euler():
    V={'a':(90,330),'b':(330,330),'c':(330,150),'d':(90,150),'e':(210,40)}; O='abdacedcb'
    # ev şekli: a ve b tek dereceli
    e=['ab','bd','da','ac','ce','ed','dc','cb']; deg={k:sum(k in x for x in e) for k in V}; assert sorted(k for k in V if deg[k]%2)==['a','b']
    tr='acedcbdab'; assert sorted(''.join(sorted(tr[i:i+2])) for i in range(8))==sorted(''.join(sorted(x)) for x in e)
    b=''.join(L(V[x[0]],V[x[1]]) for x in e)+'<polyline class="hot" points="'+' '.join(f'{V[k][0]},{V[k][1]}' for k in tr)+'"/>'+''.join(C(V[k],15,'dot' if deg[k]%2 else 'pt') for k in V)
    return svg(420,370,b,'A house drawn in one stroke. Its two odd corners are marked','trace')
def parity(n=7):
    """7×7 Işıkları Söndür: işaretli hücrelere basınca oluşan desen."""
    press={(1,1),(1,5),(3,3),(5,1),(5,5),(2,4),(4,2)}; on=[[0]*n for _ in range(n)]
    for r,c in press:
        for a,d in((0,0),(1,0),(-1,0),(0,1),(0,-1)):
            if 0<=r+a<n and 0<=c+d<n: on[r+a][c+d]^=1
    b=''.join(C((40+c*46,40+r*46),19,'lamp'+(' on' if on[r][c] else '')) for r in range(n) for c in range(n))
    return svg(356,356,b,'A Lights Out board where every light is either on or off','lights',f' data-press="{" ".join(str(r*n+c) for r,c in sorted(press))}"')
def dice():
    b=''
    for s in range(2,13):
        k=6-abs(7-s)
        for j in range(k): b+=C((30+(s-2)*30,300-j*36),13,'dot' if s==7 else 'ful')
    return svg(360,330,b+L((14,322),(346,322))+'<text x="180" y="46"></text>','The 36 results of two dice, stacked by total. Seven is the tallest','dice')
def rhythm():
    c=(180,180); b=''.join(C(c,r) for r in(150,96)); N=34
    F={1,2,3,5,8,13,21,34}; P=[k for k in range(2,N+1) if all(k%d for d in range(2,k))]
    for k in range(N):
        a=2*pi*k/N-pi/2
        for r,S,cl in((150,F,'dot'),(96,P,'ful')):
            q=(c[0]+r*cos(a),c[1]+r*sin(a)); b+=C(q,11,cl+f' b{k}') if k+1 in S else C(q,2.4,'ful')
    b+=L(c,(180,14),'hand')
    return svg(360,360,b,'Fibonacci numbers on the outer ring and primes on the inner ring, as beats','rhythm')
def catenary():
    a=170; W=640; f=lambda x:330-(a*cosh((x-W/2)/a)-a)*.62
    pts=' '.join(f'{x},{f(x):.1f}' for x in range(60,581,8)); b=''.join(L((x,f(x)),(x,372)) for x in range(80,561,30))
    b+=L((20,372),(620,372))+L((60,f(60)-26),(60,372))+L((580,f(580)-26),(580,372))+f'<polyline class="hot" points="{pts}"/>'+''.join(C((x,f(x)),12,'dot') for x in(110,200,320,440,530))
    return svg(640,392,b,'A hanging cable with five measured points on its curve','cable')
def stack(n=7):
    w,h=230,30; x=[0]; 
    for i in range(1,n): x.append(x[-1]+w/(2*i))
    x=[60+(x[-1]-v) for v in x][::-1]; b=''
    # x[0] en alt blok
    for i,v in enumerate(x): b+=f'<rect class="blk{" top" if i==n-1 else ""}" x="{v:.1f}" y="{300-i*(h+4):.1f}" width="{w}" height="{h}"/>'
    b+=L((10,332),(60+w,332))+L((60+w,332),(60+w,372)); 
    com=sum(v+w/2 for v in x[1:])/(n-1); assert abs(com-(x[0]+w))<1e-6
    return svg(620,380,b,'Seven blocks leaning as far as they can without falling','stack')
FIG={'hanoikulesi':hanoi,'one-line-math-game':euler,'lights-out':parity,'compoundia':dice,'numbeats':rhythm,'vibecam':catenary,'stackingbalance':stack}
if __name__=='__main__':
    t=tour(); print(t)
    s='<body style="background:#fff;display:flex;flex-wrap:wrap;gap:20px"><style>.fig{width:420px}.fig *{fill:none;stroke:#10201c;stroke-width:1.5}.fig .hot{stroke:#c23b5e;stroke-width:4}.fig .dot{fill:#c23b5e;stroke:none}.fig .ful{fill:#10201c;stroke:none}.fig .pt{fill:#fff}</style>'
    for f in FIG.values(): s+=f()
    open('/tmp/fig.html','w').write(s)
