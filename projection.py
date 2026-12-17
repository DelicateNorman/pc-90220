"""Direct strong-residual checks on moving curved contours; python-flint 0.9."""
from flint import arb as A, ctx

def probe(n,ratio,sign,precision):
    ctx.prec=precision
    nu=A(4)/7
    mu=A(1)/5
    r=A(ratio)/2
    kappa=nu*(r-1)
    # S=z+G(x,t); a complete area-preserving coordinate chart modulo periods.
    # Evaluate at time zero; G=(1+sign*t)sin x+(1/3+t/4)cos(2x).
    # U=(0,kappa*G_xx-G_t) transports S with diffusion exactly.
    P=A(1)+A(1)/2+A(2)/9
    Pt=sign+A(1)/3
    angles=[2*A.pi()*i/n for i in range(n)]
    direct=predicted=missing=reversed=checkP=checkPt=A(0)
    for x in angles:
        p=x.cos()-2*(2*x).sin()/3
        pt=sign*x.cos()-(2*x).sin()/2
        H=-x.sin()-4*(2*x).cos()/3
        Hx=-x.cos()+8*(2*x).sin()/3
        ux=kappa*Hx-pt
        g2=1+p*p
        checkP+=g2/n
        checkPt+=2*p*pt/n
        for s in angles:
            # Use h^2 so even fractional exponents give polynomials.
            if ratio%2:
                h=2+s.cos()
                f=h*h
                fp=-2*h*s.sin()
                fpp=2*s.sin()**2-2*h*s.cos()
                ft=2*h*(2*s).cos()
                power=h**(ratio-2)
            else:
                assert ratio in (6,10)
                f=s.sin()+(2*s).cos()/3
                fp=s.cos()-2*(2*s).sin()/3
                fpp=-s.sin()-4*(2*s).cos()/3
                ft=s.sin()
                power=f**(ratio//2-1)
            # Compare the actual vector residual dotted with b to the asserted law.
            # Cancel the common strictly positive factor P^r on both sides.
            fs=ft+kappa*H*fp
            a=g2*fpp+H*fp
            lap_x=-a
            lap_z=p*a+2*p*H*fp+f*Hx
            Rx=-fs-nu*lap_x-mu*f
            Rz=p*fs+f*pt-f*ux-nu*lap_z+mu*f*p
            direct+=f*power*(-Rx+p*Rz)
            curl=fp*g2+f*H
            predicted+=power*(f*(Pt*f+P*ft)+mu*P*f*f+nu*r*curl**2)
            missing+=Pt*f*f*power
            reversed+=2*f*f*power*p*ux
    assert (checkP-P).contains(0) and (checkPt-Pt).contains(0)
    residual=(direct-predicted)/(n*n)
    assert residual.contains(0) and abs(residual)<A('1e-28')
    for wrong in (missing,reversed):
        assert abs(residual+wrong/(n*n))>A('1e-5')
    return float(abs(residual).upper())

if __name__=='__main__':
    # Frequencies in each angular variable below 20, so both grids integrate exactly.
    for n,prec in [(23,160),(32,224)]:
        cases=[probe(n,r,s,prec) for r in (3,5,6,10) for s in (-1,1)]
        print('grid',n,'bits',prec,'cases',len(cases),'max radius bound',max(cases))
    print('16 residual comparisons; 32 wrong derivative/stretching controls')
