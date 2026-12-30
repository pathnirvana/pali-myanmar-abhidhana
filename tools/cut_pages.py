"""Cut dictionary pages into strips for the readers.
usage: python3 tools/cut_pages.py BOOK [PAGES [FORCE]]     PAGES e.g. 5,9,100-120 (default: all)
FORCE, set by hand after looking: 2 = two columns, N = two columns without a running header, F = full width, V / U = full width printed sideways (turned a quarter clockwise / anticlockwise first), B = title banner over two columns
Two-column pages -> L1 L2 L3 R1 R2 R3, other pages -> F1 F2 F3; blank pages -> blank.txt.
Every connected ink shape goes whole into one strip, so letters are never sliced; the cut between strips
runs (tilted with the print) through the widest clear gap between two lines near each third of the column.
Reads scans/BOOK.pdf (see sources.csv). Writes work/strips/BOOK/pN_XX.png and work/meta/BOOK.json {page:{kind,strips:{name:lines},flags}}."""
import sys,os,subprocess,json,tempfile
from multiprocessing import Pool
import numpy as np
from PIL import Image
from scipy import ndimage as nd
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; B=ROOT+'work/'
BANNERY={('08',41):1170,('08',819):700,('10',49):1184}   # title banner without a printed rule under it: row of the empty gap below the title, set by hand after looking
KEEPINK={('08',849),('10',981)}   # a dark stain over text at the page edge: nothing is blanked, the letters under it can partly be read
KEEPFOOT={'24':{323,355,451,659},'14':{115,179,195,707,723,771}}   # last line is text, not a printer's signature line (all removed lines are looked at by hand after every cut)
SPECK=int(os.environ.get("SPECK","9"))   # smallest mark kept, in pixels; SPECK=4 for worn pages
def pdf(b): return ROOT+f'scans/{b}.pdf'
def npages(b): return int([l for l in subprocess.run(['pdfinfo',pdf(b)],capture_output=True,text=True).stdout.splitlines() if l.startswith('Pages')][0].split()[1])
def render(b,p):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-scale-to','3000','-gray','-png','-singlefile',pdf(b),t+'/a'],check=True,stderr=subprocess.DEVNULL)
        return np.array(Image.open(t+'/a.png').convert('L'))
def shear(ink,s):          # ink per row, following lines that drop s px per px to the right
    h,w=ink.shape; n=max(1,w//16); out=np.zeros(h+80)
    if abs(s)*(w/2+16)>=38:
        out=np.zeros(h+400); c=np.add.reduceat(ink,np.arange(0,w,16),axis=1)
        for i in range(c.shape[1]):
            d=int(round(s*(i*16+8-w/2))); out[200-d:200-d+h]+=c[:,i]
        return out[200:200+h]
    c=np.add.reduceat(ink,np.arange(0,w,16),axis=1)
    for i in range(c.shape[1]):
        d=int(round(s*(i*16+8-w/2))); out[40-d:40-d+h]+=c[:,i]
    return out[40:40+h]
def skew(ink):
    best=max(np.arange(-.02,.0201,.001),key=lambda s:np.sum(np.diff(shear(ink,s))**2))
    if abs(best)>.0185: best=max(np.arange(-.07,.0701,.001),key=lambda s:np.sum(np.diff(shear(ink,s))**2))   # strongly tilted lines
    return float(best)
def pitch(r):
    r=r-r.mean(); a=np.correlate(r,r,'full')[len(r)-1:]; z=a[35:110]; return 35+int(np.argmax(z))
def peaks(r,P):            # rows at the middle of each printed line
    s=nd.gaussian_filter1d(r.astype(float),P*.13); th=max(4,.05*np.percentile(s,97)); c=[i for i in range(1,len(s)-1) if s[i]>=s[i-1] and s[i]>s[i+1] and s[i]>th]
    keep=[]
    for i in sorted(c,key=lambda i:-s[i]):
        if all(abs(i-j)>=.62*P for j in keep): keep.append(i)
    return sorted(keep)
def divider(ink,x0,x1,lo=.4,hi=.6):    # vertical rule near the middle: (x at top, slope, coverage)
    H,W=ink.shape; ya,yb=int(H*.2),int(H*.85); xs=np.arange(int(x0+(x1-x0)*lo),int(x0+(x1-x0)*hi)); best=(0,0,0)
    op=ink[ya:yb]; seg=(yb-ya)//40; blk=np.stack([op[i*seg:(i+1)*seg].mean(0) for i in range(40)])   # share of ink per 1/40 height
    blk=nd.maximum_filter1d(blk,3,axis=1)
    for s in np.arange(-.02,.0201,.001):
        cov=np.zeros(len(xs))
        for i in range(40): cov+=blk[i][np.clip(xs+int(round(s*((i+.5)*seg+ya-H/2))),0,W-1)]>.7
        k=int(np.argmax(cov))
        if cov[k]>best[2]*40: best=(int(xs[k]),float(s),cov[k]/40)
    return best
def wide(ink,x0,x1,lo=.35,hi=.65,R=.07):   # the same for strongly tilted pages: finer blocks, more slopes
    H,W=ink.shape; ya,yb=int(H*.2),int(H*.85); xs=np.arange(int(x0+(x1-x0)*lo),int(x0+(x1-x0)*hi)); best=(0,0,0)
    n=80; seg=(yb-ya)//n; blk=np.stack([ink[ya+i*seg:ya+(i+1)*seg].mean(0) for i in range(n)]); blk=nd.maximum_filter1d(blk,5,axis=1)
    for s in np.arange(-R,R+.0001,.001):
        cov=np.zeros(len(xs))
        for i in range(n): cov+=blk[i][np.clip(xs+int(round(s*((i+.5)*seg+ya-H/2))),0,W-1)]>.55
        k=int(np.argmax(cov))
        if cov[k]>best[2]*n: best=(int(xs[k]),float(s),cov[k]/n)
    return best
def hrule(ink,x0,x1,y0,y1):  # header rule: row with the most long horizontal ink
    a=ink[y0:y1,x0:x1]; run=nd.uniform_filter1d(a.astype(np.float32),61,axis=1)>.93; run=nd.maximum_filter1d(run.astype(np.uint8),61,axis=1); best=(0,0,0)
    for s in np.arange(-.02,.0201,.002):
        r=nd.uniform_filter1d(shear(run,s),5); k=int(np.argmax(r))
        if r[k]>best[0]: best=(r[k],k+y0,s)
    return best[0]/(x1-x0),best[1],best[2]
HANDHEAD={('4a',43):(1105,0.),('4a',747):(304,.02),('4a',797):(311,-.012),('4c',713):(645,-0.004),('4c',721):(618,-0.0),('4c',731):(589,-0.004),('06',23):(1225,0.)}
def page(a):
    b,p,force,*z=a
    try: return p,_page(b,p,force,bool(z))
    except Exception as e: return p,{'kind':'error','strips':{},'flags':[repr(e)]}
def _page(b,p,force,nofoot=False):
    asked=force; force='2' if force in('N','B') else 'F' if force in('V','U') else force
    g=render(b,p); g=np.ascontiguousarray(np.rot90(g,-1 if asked=='V' else 1)) if asked in('V','U') else g; ink=(g<150).astype(np.uint8); H,W=ink.shape; flags=[]; out=B+f'strips/{b}/'
    # very large joined shapes: photographs are blanked, from frames and rules only the long straight runs are erased
    full=ink.copy()   # still has the rules: used to find them
    lab,n=nd.label(ink,np.ones((3,3)))
    for i,(sy,sx) in enumerate(nd.find_objects(lab),1):
        h,w=sy.stop-sy.start,sx.stop-sx.start
        if h>350 and w>350 and (b,p) not in KEEPINK:
            me=lab[sy,sx]==i
            if me.sum()>.25*h*w: ink[sy,sx]=0; full[sy,sx]=0; g[sy,sx]=255; flags.append('picture removed')
            else:
                f=me.astype(np.float32); v=np.zeros_like(me)
                for ax in (0,1): v|=nd.maximum_filter1d((nd.uniform_filter1d(f,45,axis=ax)>.95).astype(np.uint8),45,axis=ax)>0
                v=nd.binary_dilation(v,iterations=2)&me
                l2,k2=nd.label(v,np.ones((3,3)))   # only long pieces are rules; short ones are parts of letters touching them
                for j,(yy,xx) in enumerate(nd.find_objects(l2),1):
                    if max(yy.stop-yy.start,xx.stop-xx.start)<200: v[yy,xx][l2[yy,xx]==j]=0
                ink[sy,sx][v]=0; g[sy,sx][v]=255; flags.append('frame or joined rules erased')
    lab,n=nd.label(ink,np.ones((3,3))); ob=nd.find_objects(lab); area=np.bincount(lab.ravel(),minlength=n+1)
    kill=np.zeros(n+1,bool)
    for i,(sy,sx) in enumerate(ob,1):
        h,w=sy.stop-sy.start,sx.stop-sx.start; edge=sy.start<=3 or sx.start<=3 or sy.stop>=H-3 or sx.stop>=W-3
        if area[i]<SPECK or (edge and (b,p) not in KEEPINK and (h>150 or w>150 or area[i]>1500)): kill[i]=1
    ink[kill[lab]]=0; full[kill[lab]]=0; g=np.where(kill[lab]&(ink==0),255,g)
    body=[i for i,(sy,sx) in enumerate(ob,1) if not kill[i] and 14<=sy.stop-sy.start<=200 and 8<=sx.stop-sx.start<=400 and ink[sy,sx].any()]
    if len(body)<4: return {'kind':'blank','strips':{},'flags':flags+([f'{len(body)} marks'] if body else [])}
    cx=np.array([(ob[i-1][1].start+ob[i-1][1].stop)/2 for i in body]); cy=np.array([(ob[i-1][0].start+ob[i-1][0].stop)/2 for i in body])
    x0,x1=int(np.percentile(cx,.5))-30,int(np.percentile(cx,99.5))+30; x0=max(0,x0); x1=min(W,x1)
    dx,ds,dc=divider(full,x0,x1) if x1-x0>W*.5 else (0,0,0)
    tilted=False
    if dc<.9 and x1-x0>W*.5:
        wx,ws,wc=wide(full,x0,x1)
        if abs(ws)>.02 and wc>=.6 and wc>dc+.05: dx,ds,dc=wx,ws,wc; tilted=True; flags.append(f'tilted rule {ws:.3f}')
    # empty gutter when the rule is missing
    two=dc>=.35
    vr=[i for i,(sy,sx) in enumerate(ob,1) if not kill[i] and sy.stop-sy.start>250 and sx.stop-sx.start<60]
    f=(dx-x0)/(x1-x0); away=two and max(divider(full,x0,x1,.06,f-.06)[2],divider(full,x0,x1,f+.06,.94)[2])>=.35
    if two and away and force!='2': two=False; flags.append('table')
    if not two and 'table' not in flags and force!='F' and x1-x0>W*.5:
        z=ink[int(H*.2):int(H*.85),int(W*.42):int(W*.58)].sum(0); z=nd.uniform_filter1d(z.astype(float),9); k=int(np.argmin(z)); low=np.where(z<=z.min()+6)[0]
        if z[k]<25: dx,ds=int(W*.42)+int(low.mean()),0.; two=force=='2'; flags.append(f'gutter used, rule coverage {dc:.2f}')
        elif force=='2': dx=dx or W//2; two=True; flags.append(f'weak rule {dc:.2f}')
    hc,hy,hs=hrule(full,x0,x1,int(H*.02),int(H*.2)); top=None
    if asked=='N': pass
    elif force=='F': two=False
    elif hc>.45 and two: top=(hy,hs)   # full-width pages keep everything: a long line near the top is a table's frame, not the header rule
    elif two:  # no rule: header is a first line with a wide gap below
        tx=ink.copy()
        for i,(sy,sx) in enumerate(ob,1):
            if sy.start<H*.25 and sy.stop-sy.start<=14 or sy.stop-sy.start>200: tx[sy,sx][lab[sy,sx]==i]=0
        s=skew(ink[int(H*.2):int(H*.8),x0:x1]); r=shear(tx[:int(H*.25),x0:x1],s); pk=peaks(r,55); pk=[q for q in pk if q>H*.02]
        if hc>.12 and len([q for q in pk if q<hy-12])==1: top=(hy,hs)
        elif len(pk)>1 and pk[1]-pk[0]>85: top=(int((pk[0]+pk[1])/2),s)
        elif len(pk)>1 and any(abs(x-dx)<45 and abs(y-pk[0])<25 for x,y in zip(cx,cy)): top=(int((pk[0]+pk[1])/2),s); flags.append('header by page number')
        flags.append('header by gap' if top else 'NO HEADER FOUND')
    # first page of the dictionary part: a banner in large letters over both columns becomes its own strip F1
    ban=[(sy.stop,i) for i,(sy,sx) in enumerate(ob,1) if not kill[i] and (65 if asked=='B' else 100)<sy.stop-sy.start<400 and 50<sx.stop-sx.start<700 and sy.stop<H*.45 and ink[sy,sx].any()]
    banner=None
    if two and asked=='B' and (b,p) in BANNERY: hy=BANNERY[b,p]; top=banner=(hy,0.); flags=[f for f in flags if 'HEADER' not in f and 'header' not in f]+['banner','banner edge set by hand']
    elif two and len(ban)>=3:
        yb=max(ban)[0]; c2,y2,s2=hrule(full,x0,x1,yb,min(H-1,yb+450))
        if c2>(.1 if asked=='B' else .3): top=(y2,s2); hy=y2; banner=(y2,s2); flags=[f for f in flags if 'HEADER' not in f]+['banner']
    # set by hand after looking: (row, slope) of a curved header rule, or of the gap below a title without a rule
    if two and (b,p) in HANDHEAD:
        top=HANDHEAD[b,p]; hy=top[0]; flags=[f for f in flags if 'HEADER' not in f]+['header set by hand']
        if asked=='B': banner=top; flags.append('banner')
    def dxat(y): return dx+ds*(y-H/2)
    # split every shape between columns; shapes joined to the rule are split along it
    yy=np.arange(H)[:,None]; xx=np.arange(W)[None,:]; mid=(x0+x1)/2
    work=ink.copy(); 
    if top:
        ty=top[0]+top[1]*(xx-mid); above=yy<ty-0; 
        whole=[]
        # shapes centred above the rule go with the header; the rule itself (long, flat) is removed
        for i,(sy,sx) in enumerate(ob,1):
            if kill[i] or sy.start>top[0]+60+(200 if banner else 0): continue
            h,w=sy.stop-sy.start,sx.stop-sx.start; c=(sy.start+sy.stop)/2; t=top[0]+top[1]*((sx.start+sx.stop)/2-mid)
            if c<t+4: work[sy,sx][lab[sy,sx]==i]=0
            elif w>90 and h<max(16,.035*w): work[sy,sx][lab[sy,sx]==i]=0
            elif 14<h<130 and w<130 and c>t+8: whole.append(i)   # a letter of the first line where the page curves: not sliced
        work[yy.repeat(W,1)<np.broadcast_to(ty+5,(H,W))]*=0 if top[0]==hy else 1
        for i in whole:
            sy,sx=ob[i-1]; m=lab[sy,sx]==i; work[sy,sx][m]=ink[sy,sx][m]
    cols=[]
    if banner:
        bm=(ink>0)&(yy<banner[0]+banner[1]*(xx-mid)-6)
        ry=np.where(bm.sum(1)>3)[0]; rx=np.where(bm.sum(0)>2)[0]
        Image.fromarray(g[max(0,ry[0]-25):min(H,ry[-1]+25),max(0,rx[0]-25):rx[-1]+25].astype(np.uint8)).save(out+f'p{p}_F1.png')
    if two:
        lx=dxat(yy); band=np.abs(xx-lx)<=9
        # erase the rule: long vertical runs near the line
        v=nd.uniform_filter1d(work[:, :].astype(np.float32),45,axis=0)>.8; v=nd.maximum_filter1d(v.astype(np.uint8),45,axis=0)>0
        off=np.zeros(H); loc=np.zeros(H,bool)
        if dc>=.6:   # follow the printed rule row by row: only columns inked over most of 201 rows are rule; letters and stops beside it stay
            K=np.arange(-24,25); X=np.clip(np.rint(dxat(np.arange(H))).astype(int)[:,None]+K[None,:],0,W-1); Y=np.arange(H)[:,None].repeat(len(K),1)
            f=full[Y,X].astype(np.float32); f[:int(top[0]) if top else 0]=0
            ok=nd.uniform_filter1d(f,201,axis=0)>.6; n0=ok.sum(1); loc=n0>0
        if loc.any():
            off[loc]=(ok*K[None,:]).sum(1)[loc]/n0[loc]; r_=np.where(loc)[0]; off=np.interp(np.arange(H),r_,off[r_])
            ok=nd.maximum_filter1d(ok.astype(np.uint8),201,axis=0)>0; ok=nd.binary_dilation(ok,np.ones((1,3)))
            work[Y[ok],X[ok]]=0; got=ok.any(1)
            work[(np.abs(xx-lx-off[:,None])<=1)&~got[:,None]]=0
        else:
            work[band&v]=0; work[np.abs(xx-lx)<=1]=0
        l2,m=nd.label(work,np.ones((3,3))); o2=nd.find_objects(l2); side=np.zeros(m+1,np.uint8)
        for i,(sy,sx) in enumerate(o2,1):
            c=(sx.start+sx.stop)/2; d=c-dxat((sy.start+sy.stop)/2)
            if loc.any(): d-=off[min(H-1,(sy.start+sy.stop)//2)]
            if abs(d)<=(5 if loc.any() else 14) and sx.stop-sx.start<=14 and sy.stop-sy.start>1.3*(sx.stop-sx.start): continue   # rest of the rule
            side[i]=1 if d<0 else 2
        sm=side[l2]; cols=[('L',(sm==1)),('R',(sm==2))]
    else:
        for i in vr:   # a column line: only the line itself goes, letters touching it stay
            me=lab[ob[i-1]]==i; v=nd.maximum_filter1d((nd.uniform_filter1d(me.astype(np.float32),45,axis=0)>.95).astype(np.uint8),45,axis=0)>0
            v=nd.binary_dilation(v,iterations=2)&me; lv,kv=nd.label(me&~v,np.ones((3,3))); rest=np.zeros_like(me)
            for j,(sy_,sx_) in enumerate(nd.find_objects(lv),1):
                if sy_.stop-sy_.start>=14 and sx_.stop-sx_.start>=8: rest[sy_,sx_]|=lv[sy_,sx_]==j
            work[ob[i-1]][me&~rest]=0
        cols=[('F',work>0)]
    st={'F1':0} if banner else {}; pit=None; info=[]
    for nm,mask in cols:
        m=mask.astype(np.uint8)
        l3,k=nd.label(m,np.ones((3,3))); o3=nd.find_objects(l3); big=[s for s in o3 if s[0].stop-s[0].start>=14 and s[1].stop-s[1].start>=8]
        if not big: info.append((nm,m,l3,o3,None)); continue
        a,c=min(s[1].start for s in big),max(s[1].stop for s in big); y0,y1=min(s[0].start for s in big),max(s[0].stop for s in big)
        sub=m[y0:y1,a:c]; s=skew(sub); r=shear(sub,s); info.append((nm,m,l3,o3,(a,c,y0,y1,s,r)))
        if y1-y0>500 and pit is None: pit=pitch(r)
    P=pit or 60; low=False
    # printer's signature line: last line of L, more than half a line lower than the end of a full R column
    if two and info[0][4] and info[1][4]:
        q,q2=info[0][4],info[1][4]; pk=peaks(q[5],P); pr=peaks(q2[5],P)
        if len(pk)>3 and len(pr)>3:
            yl=pk[-1]+q[2]; yr=pr[-1]+q2[2]; low=.45*P<yl-yr<4*P and yr>H*.7
            if low and nofoot:
                nm,m,l3,o3,_=info[0]; a,c,y0,y1,s,r=q; u,v=pk[-2],pk[-1]; cut=u+int(.3*P)+int(np.argmin(nd.uniform_filter1d(r[u+int(.3*P):v-int(.25*P)].astype(float),5)))
                for e,o in enumerate(o3,1):
                    t=s*((o[1].start+o[1].stop)/2-a-(c-a)/2)
                    if (o[0].start+o[0].stop)/2-y0-t>cut:
                        k0=int(y0+cut+t)-o[0].start   # a pen stroke can join letters of the last text line to the signature line: only the part below the cut goes
                        m[o][(l3[o]==e)&(np.arange(o[0].stop-o[0].start)[:,None]>=(k0 if k0>25 else 0))]=0
                l3,k=nd.label(m,np.ones((3,3))); o3=nd.find_objects(l3); y1=y0+cut; info[0]=(nm,m,l3,o3,(a,c,y0,y1,s,r[:cut])); flags.append('footer removed')
    for nm,m,l3,o3,q in info:
        if q is None:
            for t in '123': st[nm+t]=0; Image.new('L',(400,60),255).save(out+f'p{p}_{nm}{t}.png')
            continue
        a,c,y0,y1,s,r=q; pk=peaks(r,P); h=y1-y0; cuts=[]; gaps=[]
        if nm=='F':        # large type (covers, titles): rows closer than the letters are high belong to one line
            hs=[(o[0].start-y0,o[0].stop-y0) for o in o3 if o[0].stop-o[0].start>=14 and o[1].stop-o[1].start>=8]; j=0
            while j<len(pk)-1:
                u,v=pk[j],pk[j+1]; z=[e-d for d,e in hs if d<v+4 and e>u-4]
                if z and v-u<.9*(max(z) if h<=500 else np.percentile(z,75)): del pk[j if r[u]<r[v] else j+1]
                else: j+=1
        for i in range(len(pk)-1):
            u,v=pk[i],pk[i+1]; d=v-u; z0=int(u+.25*P); z1=int(v-.25*P)+1
            if z1<=z0: z0,z1=(u+v)//2,(u+v)//2+1
            seg=r[z0:z1]; bestrun=(0,z0+int(np.argmin(nd.uniform_filter1d(seg.astype(float),3)))); j=0
            while j<len(seg):
                if seg[j]<=1:
                    e=j
                    while e<len(seg) and seg[e]<=1: e+=1
                    if e-j>bestrun[0]: bestrun=(e-j,z0+(j+e)//2)
                    j=e
                else: j+=1
            y=bestrun[1]; gaps.append((i+1,y,bestrun[0],float(r[max(0,y-1):y+2].mean())))
        # shapes that would straddle each gap
        xm=(c-a)/2; ex=[]
        for e,o in enumerate(o3,1):
            t=s*((o[1].start+o[1].stop)/2-a-xm); ex.append((o[0].start-y0-t,o[0].stop-y0-t))
        ex=np.array(ex)
        def cost(gp,t):
            i,y,run,k=gp; cr=np.sum((ex[:,0]<y-5)&(ex[:,1]>y+5)); near=np.sum((np.abs((ex[:,0]+ex[:,1])/2-y)<4)); return cr*3+near*2+min(k,60)*.05-min(run,16)*.12+abs(y-t)/P*.35
        used=0
        for t in (h/3,2*h/3):
            gg=[x for x in gaps if x[0]>used and abs(x[1]-t)<5*P]
            if not gg: cuts.append(None); continue
            x=min(gg,key=lambda x:cost(x,t)); cuts.append(x); used=x[0]
            i,y,run,k=x; cr=int(np.sum((ex[:,0]<y-5)&(ex[:,1]>y+5)))
            if cr: flags.append(f'{nm}: {cr} shape(s) cross cut {len(cuts)}')
        ys=[x[1] if x else 10**6 for x in cuts]; nl=[x[0] if x else len(pk) for x in cuts]
        cen=np.array([0]+[(e[0]+e[1])/2 for e in ex]); part=np.where(cen<ys[0],1,np.where(cen<ys[1],2,3)).astype(np.uint8); part[0]=0
        for n,x in enumerate(cuts):   # small loose signs between the two lines beside a cut go to the nearer line, wherever the clear gap was
            if not x: continue
            u,v=pk[x[0]-1],pk[x[0]]
            for e,o in enumerate(o3,1):
                if u<cen[e]<v and o[0].stop-o[0].start<.75*P and (cen[e]<x[1])!=(cen[e]<(u+v)/2) and not (cen[e]>=x[1] and cen[e]-u>.75*P): part[e]=n+1 if cen[e]<(u+v)/2 else n+2
        pm=part[l3]
        counts=[nl[0],nl[1]-nl[0],len(pk)-nl[1]]
        for t in (1,2,3):
            mk=pm==t; ry=np.where(mk.any(1))[0]
            if not len(ry): st[f'{nm}{t}']=0; Image.new('L',(400,60),255).save(out+f'p{p}_{nm}{t}.png'); continue
            Y0,Y1=max(0,ry[0]-22),min(H,ry[-1]+22); X0,X1=max(0,a-28),min(W,c+28)
            other=nd.binary_dilation((ink>0)[Y0:Y1,X0:X1]&~mk[Y0:Y1,X0:X1],iterations=2)&~nd.binary_dilation(mk[Y0:Y1,X0:X1],iterations=2)
            im=np.where(other|((ink>0)[Y0:Y1,X0:X1]&~mk[Y0:Y1,X0:X1]),255,g[Y0:Y1,X0:X1]); im=np.where(yy[Y0:Y1]<(top[0]-40 if top else -1),255,im)
            Image.fromarray(im.astype(np.uint8)).save(out+f'p{p}_{nm}{t}.png',compress_level=6); st[f'{nm}{t}']=counts[t-1]
    return {'kind':'T' if banner else '2' if two else 'F','rule':round(dc,2),'head':round(float(hc),2),'pitch':P,'low':bool(low),'strips':st,'flags':flags}
def parse(s):
    o=[]
    for x in s.split(','): a,_,c=x.partition('-'); o+=range(int(a),int(c or a)+1)
    return o
if __name__=='__main__':
    b=sys.argv[1]; N=npages(b); FO=sys.argv[3] if len(sys.argv)>3 else ''; P=parse(sys.argv[2]) if len(sys.argv)>2 else list(range(1,N+1)); mf=B+f'meta/{b}.json'
    os.makedirs(B+f'strips/{b}',exist_ok=True); os.makedirs(B+'meta',exist_ok=True)
    for p in P:
        for x in ('L1','L2','L3','R1','R2','R3','F1','F2','F3'):
            if os.path.exists(B+f'strips/{b}/p{p}_{x}.png'): os.remove(B+f'strips/{b}/p{p}_{x}.png')
    M=json.load(open(mf)) if os.path.exists(mf) else {}
    with Pool(int(os.environ.get('JOBS','8'))) as q:
        for p,r in q.imap_unordered(page,[(b,p,FO) for p in P],chunksize=2): M[str(p)]=r
        # second pass: pages inside the dictionary part whose column rule did not print
        T=[] if FO else sorted(int(p) for p,r in M.items() if r['kind']=='2')
        if T:
            again=[(b,p,'2') for p in P if M[str(p)]['kind']=='F' and T[0]<p<T[-1] and any(p-3<=t<p for t in T) and any(p<t<=p+3 for t in T)]
            for p,r in q.imap_unordered(page,again):
                for x in '123':
                    f=B+f'strips/{b}/p{p}_F{x}.png'
                    if r['kind']=='2' and os.path.exists(f): os.remove(f)
                r['flags'].append('second pass'); M[str(p)]=r
        c=[int(p) for p,r in M.items() if r.get('low') or 'footer removed' in r['flags']]
        if len(c)>=6:
            res=max(range(16),key=lambda k:sum(x%16==k for x in c)); n=sum(x%16==res for x in c)
            if n>=6 and n>=3*len(c)/16:
                for p,r in q.imap_unordered(page,[(b,x,FO or ('2' if 'second pass' in M[str(x)]['flags'] else ''),1) for x in c if x%16==res and x in P and x not in KEEPFOOT.get(b,())]): M[str(p)]=r
            print('signature lines: residue',res,'pages',n,'of',len(c),'low last lines')
    json.dump(dict(sorted(M.items(),key=lambda k:int(k[0]))),open(mf,'w'),indent=0,ensure_ascii=False)
    bl=[p for p in M if M[p]['kind']=='blank']; old=[l for l in open(B+'blank.txt').read().split('\n') if l and l.split()[0]!=b] if os.path.exists(B+'blank.txt') else []
    open(B+'blank.txt','w').write('\n'.join(old+[f'{b} {p}' for p in sorted(map(int,bl))])+'\n')
    k={}; 
    for p in P: k[M[str(p)]['kind']]=k.get(M[str(p)]['kind'],0)+1
    print(b,k,'flagged',sum(bool(M[str(p)]['flags']) for p in P))
