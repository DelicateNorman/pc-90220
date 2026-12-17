"""Local spatial jets with prescribed, possibly curved, critical arcs."""
from sympy import symbols,diff,expand,Poly,Rational,factorial
x,y=symbols('x y')
def trace_test(k,m,bend):
    g=m*y+bend*y*y
    S=(x-g)**k*(1+2*x+y)
    stream=x*y+x*x*y-y**3
    ux,uy=-diff(stream,y),diff(stream,x)
    kappa=Rational(7,13)
    St=kappa*(diff(S,x,2)+diff(S,y,2))-ux*diff(S,x)-uy*diff(S,y)
    # First follow the implicit chart through x=y=0. Its velocity need not vanish.
    def at(z):return z.subs({x:0,y:0})
    velocity=-at(diff(St,x,k-1))/at(diff(S,x,k))
    got=at(diff(St,x,k-2)+velocity*diff(S,x,k-1))
    expected=kappa*factorial(k)*(1+m*m)
    assert got==expected
    return velocity!=0

def check():
    cases=0
    moving=0
    for k in range(2,11):
        for m,b in [(0,0),(1,0),(-2,1),(Rational(3,5),-1)]:
            moving+=int(trace_test(k,m,b))
            cases+=1
    print(cases,'arc traces including',moving,'moving implicit sections')
    # Negative control: isolated critical point defeats a claim without the arc condition.
    for k in range(2,11):
        S=sum(
            (-1)**(r//2)*factorial(k)/(factorial(r)*factorial(k-r))*x**(k-r)*y**r
            for r in range(0,k+1,2))
        assert expand(diff(S,x,2)+diff(S,y,2))==0
        assert diff(S,x,k)==factorial(k)
        assert expand(diff(S,x)**2+diff(S,y)**2-k*k*(x*x+y*y)**(k-1))==0
    print('9 harmonic isolated-point controls: nonzero directional jet, zero trace')
if __name__=='__main__':check()
