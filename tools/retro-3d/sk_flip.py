NOIR=globals().get('NOIR',False) # чорний варіант (sk_noir.py): лак, хромована рамка вікна, темна стіна
# перекидний годинник: світлий настільний корпус із козирком, у вікні — графітове табло, у кожному прорізі картка з двох половинок
studio(s,.8,.05,(1,.995,.985),.4)
area(-900,1250,1500,600,1.3e8 if NOIR else 1.7e8,(1,.985,.97) if NOIR else (1,.975,.95),target=(0,0,0)); area(1100,300,900,600,3e7,(.94,.97,1))
shell=mat('shell','#8d8a83',0,.36,coat=.3,coat_rough=.12,noise=('bump',.9,.9,.9,2),bump_d=.05,scale=.4); inner=mat('inner','#7b7871',0,.5,spec=.35); wall=mat('wall','#1b1a18',0,.5); lip=mat('lip','#a9a59c',.0,.3,coat=.4)
face=mat('face','#1c1b1a',0,.55,spec=.35,noise=('bump',.9,.9,.9,2),bump_d=.12,scale=.4); card=mat('card','#0b0b0a',0,.54,spec=.36,noise=('bump',1.1,1.1,1.1,2),bump_d=.05,scale=.3); edge=mat('edge','#7a756b',0,.5,spec=.4); pin=mat('pin','#8f8b84',1,.32); rub=mat('rub','#2b2926',0,.7)
floor=mat('desk','#75726c',0,.75,spec=.2,noise=('bump',.5,.5,.5,2),bump_d=.06,scale=.5); plane(5000,5000,floor,0,0,-59,uv=False)
btn=shell
if NOIR:
    shell=mat('shell','#0b0b0c',0,.3,coat=.7,coat_rough=.08,noise=('bump',.9,.9,.9,2),bump_d=.03,scale=.4); inner=mat('inner','#060607',0,.4,spec=.16,coat=.12,coat_rough=.25); wall=mat('wall','#8d9094',1,.28); lip=mat('lip','#c9ccd0',1,.2)
    btn=mat('btn','#121214',0,.34,spec=.3,coat=.3,coat_rough=.12); card=mat('card','#050505',0,.5,spec=.2,noise=('bump',1.1,1.1,1.1,2),bump_d=.05,scale=.3); face=mat('face','#040404',0,.55,spec=.15,noise=('bump',.9,.9,.9,2),bump_d=.12,scale=.4); pin=mat('pin','#c4c6c9',1,.25); edge=mat('edge','#8b8c8e',0,.5,spec=.4); rub=mat('rub','#050505',0,.7)
    floor.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.011,.0112,.0125,1)
ph=PH; X,Y,BW,BH=L['body']; x,y,ww,hh=L['win']; RR=40 if ph else 54; E=7 if ph else 14; DP=-13
if not ph:
    for fx in (X+BW*.12,X+BW*.88-96): ring(fx,Y+BH-14,96,28,9,[(0,-58),(0,-26)]+arc(0,-26,5,-20,6),rub,cap=True)
ring(X,Y,BW,BH,RR,[(0,-59),(0,-E+4)]+arc(0,-E+4,E,5,18)+[(E+(4 if ph else 8),5)]+arc(E+(4 if ph else 8),5,E+(6 if ph else 11),1,8,-1)[1:]+[(E+(6.5 if ph else 12),-3)],shell) # козирок по краю
q=E+(6 if ph else 11); RW=22 if ph else 28; ks=L['keys']
slab((X+q,Y+q,BW-2*q,BH-2*q,RR-q),[(x+5,y+5,ww-10,hh-10,RW-5)]+[(k[0]-3,k[1]-3,k[2]+6,k[3]+6,k[3]/2+3) for k in ks.values()],inner,0,8,.8); pl(X+20,Y+20,BW-40,BH-40,blk,-56)
ring(x,y,ww,hh,RW,[(0,-.2)]+arc(0,.2,2.4,2.6,6)+arc(2.4,2.6,5,.4,6,-1)[1:]+[(5+(6 if not ph else 4),DP)],lip)
inn=10 if not ph else 8; cards=list(L['fl'].values())+L['days']; g=4.5 if not ph else 3.5
slab((x+inn,y+inn,ww-2*inn,hh-2*inn,RW-inn),[(a[0]-g,a[1]-g,a[2]+2*g,a[3]+2*g,7 if a[3]>200 else 5) for a in cards],face,DP,4,.8); pl(x+inn,y+inn,ww-2*inn,hh-2*inn,mat('deep','#020202',0,.9),DP-24)
def leaf(x,y,w_,h_,z,r_): ring(x,y,w_,h_,r_,[(0,z-1.4)]+arc(0,z-.8,.8,z,4),edge,zr=z,cap=True) # стос карток за передньою
# передня картка опукла: верх ловить світло, до петлі й до низу темнішає
def half(x,y,w_,h_,z,r_,b,skew): cx,cy=C(x,y,w_,h_,z); keycap(w_,h_,r_,z,z-1.6,card,cx,cy,lambda v:b*(1-abs(v+skew)**2.2),1,n=30)
for a in cards:
    x_,y_,w_,h_=a; m=h_/2; big=h_>200; n=4 if big else 2; r_=7 if big else 4; Zc=DP-3
    for i in range(n,0,-1): st=i*(1.6 if big else 1.2); leaf(x_+.8,y_+m+1+st,w_-1.6,m-1,Zc-i*2.4,r_); leaf(x_+.8,y_-st*.7,w_-1.6,m-1,Zc-i*2.4,r_)
    b=(5.5 if big else 2.4)*(.8 if ph else 1); half(x_,y_,w_,m-1,Zc-1.2,r_,b,0); half(x_,y_+m+1,w_,m-1,Zc,r_,b,0)
    pw=7 if big else 4; h2=24 if big else 12
    for px in (x_-g+.3,x_+w_+g-pw-.3): ring(px,y_+m-h2/2,pw,h2,1.6,[(0,Zc-6)]+arc(0,Zc,1.4,Zc+2.2,5),pin,zr=Zc+2,cap=True)
for x_,y_,w_,h_ in ks.values():
    ring(x_-3,y_-3,w_+6,h_+6,h_/2+3,[(-.4,0),(.4,-.4),(1,-1.4),(1.2,-22)],wall); pl(x_,y_,w_,h_,blk,-22)
    t=4.5-(6 if DN else 0); cx,cy=C(x_,y_,w_,h_,4.5); sweep('btn',w_,h_,h_/2,[(0,t-22),(0,t-2.6)]+arc(0,t-2.6,2.8,t,8),btn,cx,cy,0,cap=True)
