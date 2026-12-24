"""Рух картки перекидного годинника → CSS-кадри. Картка — стрижень на петлі: рушає з місця сама, падає під вагою, гальмується повітрям, б'ється об стопку."""
import math
def sim(g=150.,c=1.6,th=6.,rest=.32):
    a=math.radians(th); w=0.; t=0.; dt=1/20000; out=[(0,0.)]; hits=0; tail=0
    while t<3:
        w+=(g*math.sin(max(a,.02))*(1 if a<math.pi*.97 else 0)+(1300*(math.pi-a) if hits else 0)-c*w*abs(w)*.35-c*w)*dt; a+=w*dt; t+=dt  # після удару картку притискає пружина стопки
        if a>=math.pi:
            a=math.pi; hits+=1; w=-w*rest
            if hits==1: hit=t
            if hits>=3 or abs(w)<.35: break
        out.append((t,(math.degrees(a)-th)*(180/(180-th))))
    return out,hit,t
pts,hit,T=sim()
def at(x): return min(pts,key=lambda p:abs(p[0]-x))[1]
ks=sorted({round(hit/T*100*i/14,1) for i in range(15)}|{round((hit+(T-hit)*i/8)/T*100,1) for i in range(9)})
def when(deg): return next(p[0] for p in pts if p[1]>=deg)/T*100
if __name__=='__main__':
    print('/* T=%.3f hit=%.1f%% t90=%.1f%% */'%(T,hit/T*100,when(90)))
    # дві половинки: flFall — стара верхня падає до ребра, flLand — нова нижня опускається від ребра
    e=round(when(90),1); P=[(k,at(k*T/100) if k<100 else 180) for k in ks]
    F=[(k,-a) for k,a in P if a<90]+[(e,-90),(100,-90)]; D=[(0,90),(e,90)]+[(k,180-a) for k,a in P if a>90]
    # у index.html перший кадр flLand — opacity .01 і rotateX(0) до ребра: Safari 12 не малює наперед аркуш, що стоїть ребром
    for n,K in (('flFall',F),('flLand',D)): print('@keyframes %s { %s }'%(n,' '.join('%s%% { transform: rotateX(%.1fdeg); }'%(('%.1f'%k).rstrip('0').rstrip('.'),a) for k,a in K)))
