studio(s,.92,.42,(1,.995,.985),.3)
area(-W*.6,H*.9,760,520,3.2e6,(1,.97,.93),target=(-W*.1,0,0)); area(W*.75,H*.15,420,240,4.5e5,(.85,.92,1))
alu=mat('alu','#c3c6ca',1,.34,aniso=.6,tangent='uv',bump=TX+'brush.png',bump_d=.22,scale=.5)
for n in alu.node_tree.nodes:
    if n.type=='TEX_IMAGE': n.extension='REPEAT'
shell=mat('shell','#17181a',0,.42,spec=.5,noise=('bump',.55,.55,.55,3),bump_d=.12,scale=.5)
pb=mat('pb','#0b0b0c',0,.16,coat=.6); chrome=mat('chrome','#e4e7ea',1,.13); satin=mat('satin','#aeb3b9',1,.3); steel=mat('steel','#c4c8cd',1,.22)
wall=mat('wall','#08080a',0,.35)
lcdm=mat('lcd','#0b0805',0,.3,coat=.12,coat_rough=.16,spec=.25)
X,Y,BW,BH=L['body']
# shell and face plate
ring(X,Y,BW,BH,30,[(0,-60)]+[(0,-14)]+arc(0,-10,9,1.5,10)+[(12,1.5),(13,-6)],shell,z=0)
lcds=[L[k] for k in ('lcd','fc','cells') if k in L]; small=[L[k] for k in ('alarmcell','fxcell') if k in L]; plates=[L['tuner'],L['tape']]; wells=L['wells']
rnd=[L[k] for k in ('s1','s2','t1','t2') if k in L]
holes=[(x+5,y+5,ww-10,hh-10,12) for x,y,ww,hh in lcds]+[(x+3,y+3,ww-6,hh-6,7) for x,y,ww,hh in small]+[(x+4,y+4,ww-8,hh-8,9) for x,y,ww,hh in plates]+[(x,y,ww,hh,8) for x,y,ww,hh in wells]+[(x+6,y+6,ww-12,hh-12,ww/2-6) for x,y,ww,hh in rnd]
slab((X+12,Y+12,BW-24,BH-24,20),holes,alu,0,10,.9,(1100,420))
pl(X+14,Y+14,BW-28,BH-28,blk,-50)
def screen(r,rad,t):
    x,y,ww,hh=r; bezel(x,y,ww,hh,rad,t*.42,chrome,3.2,2); q=t*.36; bezel(x+q,y+q,ww-2*q,hh-2*q,rad-q,t*.68,pb,2.2,8,wall); pl(x+t*.7,y+t*.7,ww-1.4*t,hh-1.4*t,lcdm,-7)
for r in lcds: screen(r,16,11)
for r in small: screen(r,10,7)
for r in plates:
    x,y,ww,hh=r; bezel(x,y,ww,hh,13,5,chrome,3.4,3); bezel(x+4,y+4,ww-8,hh-8,9,5,pb,1.6,14,wall); pl(x+6,y+6,ww-12,hh-12,mat('well','#0c0c0d',0,.5),-16)
def speaker(r):
    x,y,D,_=r; R=D/2; q=R/122; cx,cy=C(x,y,D,D,0)
    S=lambda d,prof,m,**k: sweep('sp',d,d,d/2,prof,m,cx,cy,0,seg=64,**k)
    S(D,[(0,0)]+arc(0,3*q,4*q,8*q,8)+[(6*q,8.6*q)]+arc(6*q,8.6*q,10*q,5*q,8,-1)+[(10.5*q,2*q)],chrome)
    S(D-20*q,[(0,2*q),(.6*q,3*q),(13*q,3*q)]+arc(13*q,3*q,16*q,0,6,-1)+[(16.2*q,-3*q)],mat('fl','#1d1e20',0,.38,coat=.3))
    r0=R-26*q; rub=mat('rub','#0b0b0c',0,.5,spec=.5); cone=mat('cone','#1c1c1f',0,.6,noise=('bump',.9,.9,.9,4),bump_d=.3,scale=.5)
    S(2*r0,[(-q,-3*q),(0,-q)]+[(i/16*16*q,(7*math.sin(math.pi*i/16)-1)*q) for i in range(17)],rub)
    P=r0-40*q; S(2*r0,[(16*q+i/60*P,(-1-34*(i/60)**.86+.5*math.sin(i/60*math.pi*14)*(i>3)*(i<58))*q) for i in range(61)],cone)
    k=30*q; S(2*k,[(0,-31*q),(.4*q,-29.5*q)]+[(i/14*k*.999,(-29.5+13*math.sqrt(max(0,1-(1-i/14)**2)))*q) for i in range(1,15)],mat('dc','#aab0b8',1,.25))
    n=6 if R>90 else 4
    for i in range(n): t=math.radians(30+360/n*i+(15 if n==4 else 0)); screw(cx+(R-16.5*q)*math.cos(t),cy+(R-16.5*q)*math.sin(t),3*q,4.2*q,steel,blk,rot=t)
for r in rnd: speaker(r)
# cassette: 332x176 design units inside the door, centred
x,y,ww,hh=L['tape']; f=min((ww-34)/340,(hh-20)/180); cw,ch=340*f,178*f; tx=x+(ww-cw)/2; ty=y+(hh-ch)/2+1*f
U=lambda px,py: (tx+px*f,ty+py*f)
cr=mat('cr','#a39776',0,.42,spec=.5,noise=('bump',.7,.7,.7,2),bump_d=.05,scale=.4); lab=mat('lab','#ffffff',0,.62,img=TX+'label.png',gain=.6,spec=.3); dkp=mat('dkp','#121113',0,.3)
Z=-4
def R4(px,py,pw,ph,r): a_,b_=U(px,py); return (a_,b_,pw*f,ph*f,r*f)
hol=[R4(86,69,168,50,25),R4(100,156,10,10,5),R4(230,156,10,10,5),R4(131,159,9,9,1),R4(200,159,9,9,1)]
slab(R4(0,0,340,178,10),hol,cr,Z,8,1.3)
slab(R4(26,9,288,138,6),[R4(82,65,176,58,29)],lab,Z+.5,.3,.15,(288*f,138*f))
# label print must follow the label itself
o=s.collection.objects[-1]; lcx,lcy=C(*R4(26,9,288,138,6)[:4],z=Z+.5); l=o.data.uv_layers['UVMap']
for lp in o.data.loops: v=o.data.vertices[lp.vertex_index].co; l.data[lp.index].uv=((v.x-lcx)/(288*f)+.5,(v.y-lcy)/(138*f)+.5)
a_,b_=U(82,65); cx,cy=C(a_,b_,176*f,58*f,Z); sweep('win',176*f,58*f,29*f,[(0,Z)]+arc(0,Z+.6,1.6*f,Z+1.8,6)+[(3.4*f,Z+1.8)]+arc(3.4*f,Z+1.8,5*f,Z,6,-1)+[(5.2*f,Z-10)],cr,cx,cy,0)
pl(tx+60*f,ty+50*f,220*f,90*f,dkp,Z-10)
tape=mat('tape','#1d0f09',0,.33,spec=.6,noise=('bump',.001,.001,.001,0),bump_d=0); hubm=mat('hub','#b5ae9c',0,.4)
def pack(px,R):
    a_,b_=U(px,94); cx,cy=C(a_,b_,0,0,Z-5); prof=[(0,Z-10),(0,Z-5.4)]
    for i in range(1,60): prof.append((i/60*(R-17)*f,Z-5+.22*math.sin(i*2.4)))
    sweep('pk',2*R*f,2*R*f,R*f,prof+[((R-17)*f,Z-9)],tape,cx,cy,0,seg=64)
    sweep('hb',40*f,40*f,20*f,[(0,Z-6),(.5,Z-4.4),(5*f,Z-4.4),(5.5*f,Z-9)],hubm,cx,cy,0,seg=64)
pack(118,46); pack(222,30)
# trapezoid at the head opening
tr=bpy.data.meshes.new('tr'); P=[(84,178),(96,148),(244,148),(256,178)]; b2=1.6; V=[]
for zz,ins in ((Z,0),(Z+2.6,b2)):
    for i,(px,py) in enumerate(P):
        px+= ins*(1 if i<2 else -1); py+=ins*(1 if i in (1,2) else 0); a_,b_=U(px,py); q=C(a_,b_,0,0,zz); V.append((q[0],q[1],zz))
tr.from_pydata(V,[],[(0,3,2,1),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]); tr.update(); o=bpy.data.objects.new('tr',tr); s.collection.objects.link(o); tr.materials.append(cr)
import bmesh; bm=bmesh.new(); bm.from_mesh(tr); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(tr); bm.free()
for px,py in ((105,161),(235,161)): a_,b_=U(px,py); cx,cy=C(a_,b_,0,0,Z+2.7); sweep('h',11*f,11*f,5.5*f,[(0,Z+2.62),(.5,Z+2.75)],blk,cx,cy,0,cap=True)
for px,py in ((135.5,163.5),(204.5,163.5)): a_,b_=U(px,py); cx,cy=C(a_,b_,0,0,Z+2.7); sweep('h',10*f,10*f,1.5,[(0,Z+2.62),(.4,Z+2.75)],blk,cx,cy,0,cap=True)
for i,(px,py) in enumerate(((13,12),(327,12),(13,164),(327,164),(170,157))): a_,b_=U(px,py); scr(a_,b_,5.6*f,steel,Z+(2.6 if i==4 else 0),rot=.4+i*1.1)
for sx in (6,10,330,334): a_,b_=U(sx,55); cx,cy=C(a_,b_,0,80*f,Z); box(1.6*f,80*f,1.2,cr,cx,cy,Z-.2)
# keys
ksil=mat('ks','#c9cdd2',1,.3,aniso=.6,tangent='uv',bump=TX+'brush.png',bump_d=.12,scale=.4); kor=mat('kor','#8e1a06',0,.26,coat=.6,coat_rough=.06)
for i,(x,y,ww,hh) in enumerate(wells): ring(x,y,ww,hh,8,[(-.6,0),(.3,.7),(1.4,.5),(2,-1),(2.2,-26)],wall); pl(x,y,ww,hh,blk,-26)
hh0=5
for n,(x,y,ww,hh) in L['keys'].items():
    t=hh0-(9 if DN else 0); m=kor if n=='play' else ksil; cx,cy=C(x,y,ww,hh,hh0)
    keycap(ww,hh,5,t,t-30,m,cx,cy,lambda v:-2.2*(1-v*v)-(max(0,v-.42)*1.72)**2*4.2-(max(0,-v-.82)*5)**2*.5,2.2,uv=(700,260))
# volume knob: knurled skirt, spun cap
spun=mat('spun','#ccd0d5',1,.24,aniso=.75,tangent='radial'); kblk=mat('kb','#141416',0,.38,spec=.5)
knob(L['vol'],spun,kblk,16,40,1.1,chrome)
if kind!='phone':
    for i,(px,py) in enumerate(((X+25,Y+25),(X+BW-25,Y+25),(X+25,Y+BH-25),(X+BW-25,Y+BH-25))): scr(px,py,7,steel,0,rot=.3+i*.9)
