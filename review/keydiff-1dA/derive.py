"""17 focus 1d-A derivations (c16_yiqine_4, 2026-12-12). Each block prints a verdict line."""
import sympy as sp, math
from fractions import Fraction
out={}
# math.hd-ym.2024.q21.1 -- b_t from the printed Q
def bs(Q,m):
    b=[0]
    for t in range(m): b.append(min(n for n in range(b[-1]+1,len(Q)+1) if Q[n-1]>t))
    return b[1:]
P=[3,1,2,2,3,1,2,3]; print('hd-ym-2024 q21.1 printed Q len',len(P),'needs m^2=9 ->',bs(P,3))
for cand in ([3,1,2,2,1,3,1,2,3],[3,1,2,2,3,1,1,2,3],[3,1,2,2,3,1,2,1,3],[3,1,2,1,2,3,1,2,3]):
    ok=all(len(set(cand[3*k:3*k+3]))==3 for k in range(3)); print('  valid 9-term',cand,ok,bs(cand,3))
# math.hd-qm.2018-li.q15.1 -- DC under AD=3BC (printed) and AD=sqrt3 BC
t=sp.symbols('t',positive=True)
for name,k in (('AD=3BC',3),('AD=sqrt3*BC',sp.sqrt(3))):
    BD=t; BC=sp.sqrt(3)*t; AD=k*BC   # triangle BDC: angle BDC=2pi/3, C=pi/6 -> DBC=pi/6, BD=DC=t, BC=sqrt3 t
    eq=sp.Eq(AD**2+BD**2-2*AD*BD*sp.Rational(1,2),7)
    print('hd-qm-2018-li q15.1',name,'DC =',sp.nsimplify(sp.solve(eq,t)[0]), float(sp.solve(eq,t)[0]))
# math.hd-qm.2018-li.q17.2 -- fold angle theta = angle A1ED
th=sp.symbols('theta')
D=sp.Matrix([0,0,0]);C=sp.Matrix([0,1,0]);B=sp.Matrix([1,1,0]);E_=sp.Matrix([1,0,0])
A1=E_+sp.Matrix([sp.cos(th)*(-1)*(-1),0,0])  # placeholder replaced below
A1=sp.Matrix([1-sp.cos(th),0,sp.sin(th)])     # E=(1,0,0), ED along -x, A1E=1 makes angle theta with ED, A1 in plane y=0 (perp to BE)
n=(C-A1).cross(D-A1); v=B-A1
s=sp.simplify(sp.Abs(v.dot(n))/(v.norm()*n.norm()))
for tv in (sp.pi/3,sp.pi/2,2*sp.pi/3):
    print('hd-qm-2018-li q17.2 theta',tv,'sin =',sp.nsimplify(sp.simplify(s.subs(th,tv))))
print('  sqrt6/4 =',float(sp.sqrt(6)/4))
# physics.bjgk.2024.q9 -- a=4 sin(2.5 pi t), up positive; x = -a/omega^2
for tt in (0.2,6.2):
    a=4*math.sin(2.5*math.pi*tt); print(f'bjgk-2024 q9 t={tt}: a={a:+.3f} -> phone',('above' if a<0 else 'below'),'equilibrium; B true' if a<0 else '; B false')
print('  A: t=0 a=0 -> at equilibrium, spring force = mg != 0 -> A false; C: 0..0.2 s from equilibrium to extreme -> KE decreases -> C false; D: T=0.8 s, w=2.5pi, amp 4 -> D true')
# physics.bjgk.2025.q20.3
e=1.6e-19; k=9e9; a=5.3e-11; E0=13.6
print('bjgk-2025 q20.3 energy criterion eEa>=|E0|: E =',E0/a,' | force criterion eE>=ke^2/a^2: E =',k*e/a**2,' ratio',(k*e/a**2)/(E0/a),' (|E0|=ke^2/2a ->',k*e*e/(2*a)/e,'eV)')
# physics.hd-ym-2026-fk.q21.2 b -- spot radius between d1,d2
v0,dv=1.0,0.05; T=1.0
def R(z): # max over u in [v0,v0+dv] of |sin(pi z/(u T))| (radius / (2 m v/(eB)))
    return max(abs(math.sin(math.pi*z/(u*T))) for u in [v0+dv*i/2000 for i in range(2001)])
zs=[v0*T+(dv*T)*i/10 for i in range(11)]
print('hd-ym-2026-fk q21.2b spot radius d1->d2:',[round(R(z),4) for z in zs])
# physics.xc-ym.2025.q20.1 -- force along the disk axis for an electron moving in the disk plane
import numpy as np
def fz(theta_deg,B,U):  # x = +B direction, disks in x-y plane, axis z; E-force on electron taken +z*U (sign of U fixed)
    v=np.array([math.cos(math.radians(theta_deg)),math.sin(math.radians(theta_deg)),0]); Bv=np.array([B,0,0])
    return (-np.cross(v,Bv))[2]*1.0 + U*1.0
for mode,(B,U) in {'1':(0,0),'2':(1,1),'3':(-1,1)}.items():
    print('xc-ym-2025 q20.1 mode',mode,{th:round(fz(th,B,U),3) for th in (90,270)},'(0 = forces balance -> exits)')
# physics.hd-em-2023.q16.3 -- which connection
print('hd-em-2023 q16.3 Rx=5 vs sqrt(RA*RV)=',math.sqrt(0.2*3000),'-> Rx small -> ammeter external: only voltmeter shunt error (C); D describes internal connection, not this experiment')
# physics.hd-em.2017.q21.2 (1) circuit: traced from fig 5 at 600 dpi by 3 models (fig5.out): c1 G||R1 (ammeter), c2 + E + R0 (ohmmeter), c3 + R3 (voltmeter); E positive toward B
print('hd-em-2017 q21.2 (1): c1 ammeter, c2 ohmmeter, c3 voltmeter; ohm mode: current leaves battery + -> B -> Rx -> A -> G, so B = black (battery +), A = red.')
print('   A: c1 current, B black -> TRUE (A is red/black fixed by the battery, the same for all ranges)')
print('   B: c2 is ohm, not voltage -> FALSE ; C: c2 ohm, B black -> TRUE ; D: c3 voltage but B is black, not red -> FALSE  => AC (= official)')
# (2) needle: 50 mA range on the 0..50 row, 1 mA per division; 3 models read 21.0/21.0/22.0 (hdem17.out); ohm x10: 19 x 10 = 190
print('   ②: 3 reads 21.0, 21.0, 22.0 mA; ohm 19,19,19 -> x10 = 190 Ohm  => 21.0 ; 1.9e2 (= official)')
# (3) 2 kOhm, mid-scale 15 -> x100 gives 20 on the dial: B (x100), A (short), D (zero)
print('   ③: centre 15 Ohm -> 2 kOhm needs x100 (reads 20); change range -> short probes -> re-zero: B A D (= official)')
# (4) I = E/(R_in + Rx): hyperbolic, decreasing, concave up, finite at Rx=0
import numpy as np
Rin=15.0; Rx=np.linspace(0,200,5); I=1.5/(Rin+Rx); print('   ④ I(Rx) =',np.round(I,4),' second difference >0 (concave up):',bool(np.all(np.diff(I,2)>0)))
print('   fig 7 vertical labels from the pdf text layer: only C and D carry "I" (x=329, x=431 at y=179); A and B are unlabelled straight lines (= 1/I vs Rx is linear: 1/I=(Rin+Rx)/E).')
print('   1/I = (Rin+Rx)/E is a straight increasing line with intercept Rin/E>0 -> panel A (positive intercept). Panel B starts at Rx>0 on the axis (negative intercept) -> wrong. C = I hyperbola -> right. D concave down -> wrong.  => AC (= official)')
# chemtry.hd-em.2025.q15.4 -- legend read (cell.out + legend check): solid black = In, hatched = Se;
# counts (3 models identical): Se 8 corners + top/bottom centres + 1 on each of 4 side faces; In 1 on each of 4 side faces
Se=Fraction(8,8)+2*Fraction(1,2)+4*Fraction(1,2); In=4*Fraction(1,2)
print('hd-em-2025 q15.4 per cell In',In,'Se',Se,'-> In:Se =',In/Se,' formula InSe2 with Z =',In,'(= official)')
M=float(In)*115+float(Se)*79; print('   density = Z*M/(NA*a^2*c*1e-30) with Z*M =',M,'= 2x(115+79x2) =',2*(115+158),'(= official ②)')
# physics.hd-em.2016.q21.1 / xc-qm-2024.q15.1 -- micrometer structured reads (micro.out)
print('hd-em-2016 q21.1 micrometer: 3/3 structured reads 1 + 0 + 17.0x0.01 = 1.170 mm (= official 1.170, 1.168-1.172)')
print('xc-qm-2024 q15.1 micrometer: 3/3 structured reads 0 + 0 + 36.7..37.0 x0.01 = 0.367..0.370 mm (official 0.367-0.369; 2/3 read 0.367, one 0.370 at the edge)')
print('hd-qm-2021 q12.2 micrometer: the printed inset is a blurred photo; structured reads split 0.18-0.20 (no half-mm) vs 0.67 (half-mm visible): the half-mm line is not resolvable -> not provable from the page')
