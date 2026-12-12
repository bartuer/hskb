# physics.hd-ym-2026-fk.q21.2 b: electrons from O, axial speed u in [v0, v0+dv], transverse speed w in [0, v], any azimuth.
# Helix: transverse displacement at axial position z: r = (2 m w/(eB)) |sin(phi/2)|, phi = eB z/(m u) (phase turned).
# All electrons' landing points on a plate at z: union over (u,w,azimuth). The spot is the set of points; its extent =
# max over u,w of the distance from the axis = (2 m v/(eB)) max_u |sin(eB z/(2 m u))|  (w=v gives the largest radius,
# and every azimuth occurs, so the spot is a disc of that radius -- the 'shaded region' of the official figure is
# a sector of it; with all azimuths the union is the full disc).
import math
m=e=B=1.0; v0=1.0; v=0.2
for dv in (0.02,0.05,0.1):
    T=2*math.pi*m/(e*B); d1=v0*T; d2=(v0+dv)*T
    def R(z,n=4001):
        return max(abs(math.sin(e*B*z/(2*m*(v0+dv*i/(n-1))))) for i in range(n))*2*m*v/(e*B)
    zs=[d1+(d2-d1)*k/10 for k in range(11)]
    print(f'dv={dv}: radius from d1 to d2:',[round(R(z),5) for z in zs])
# Official reading: one transverse direction, the 'shaded region' = union over u of radial segments (w in [0,v]) at
# angle phi(u)/2 with length (2 m v/eB)|sin(phi(u)/2)| -> its area = integral 1/2 r^2 dtheta over the swept angles.
print('single-azimuth fan area (official shaded region) vs all-azimuth disc radius:')
for dv in (0.02,0.05):
    T=2*math.pi; d1=v0*T; d2=(v0+dv)*T
    def fan(z,n=4001):
        th=[z/(2*(v0+dv*i/(n-1))) for i in range(n)]
        A=0.0
        for i in range(n-1):
            r=2*v*abs(math.sin(th[i])); A+=0.5*r*r*abs(th[i]-th[i+1])
        return A
    print(f' dv={dv} fan area d1->d2:',[f'{fan(d1+(d2-d1)*k/10):.2e}' for k in range(11)])
