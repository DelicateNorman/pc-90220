"""Exact stress tests of the block estimate once the PDE implication is available."""
from fractions import Fraction as Q
from itertools import product

def budget():
    # Work in log base 2: alpha*n/log(2)=2 and K*n/log(2)=4.
    # Cost in each block has already been multiplied by sqrt(n).
    # q_*=1/3. Allow k/6 plus sqrt(n)*H0 on every suffix.
    total=wrong=windows=edge=0
    for length in range(1,9):
        for costs in product([0,8,9],repeat=length):  # units of 1/8; 8 still good
            good=[c<=8 for c in costs]
            factors=[Q(1,4) if ok else Q(16) for ok in good]
            errs=[Q(j+1,7) if ok else Q(0) for j,ok in enumerate(good)]
            initial=Q(2,3)
            y=initial
            for a,b in zip(factors,errs): y=a*y+b
            # Actual exponent budget C0=2**h rounded up to integer h.
            required=[Q(6*sum(costs[-k:]),8)-k for k in range(1,length+1)]
            h=max(0,max((x.numerator+x.denominator-1)//x.denominator for x in required))
            upper=Q(2**h,2**length)*initial
            exact=Q(0)
            scale=Q(1)
            for k in range(1,length+1):
                upper+=Q(2**h,2**(k-1))*errs[-k]
                exact+=scale*errs[-k]
                scale*=factors[-k]
                assert scale<=Q(2**h,2**k)
                windows+=1
            assert exact+scale*initial==y<=upper
            # A false bound, charging each output one extra block of decay.
            wrong+=int(y>Q(2**h,2**length)*initial+(upper-Q(2**h,2**length)*initial)/2)
            total+=1
            edge+=int(any(c==8 for c in costs))
    assert wrong>0
    print(total,'strings,',windows,'suffixes,',edge,'strings at cutoff,',wrong,'off-by-one failures')

def aliases():
    total=wrong=0
    for m,n in product(range(1,70),range(1,45)):
        blind=all(2*m*a%n==0 for a in range(n))
        assert blind==(2*m%n==0)
        assert not blind or n<=2*m
        wrong+=int(blind and n>m)
        # The labels are uniform on each vertical line averaged continuously.
        # Below spatial resolution n the k-th label moment vanishes by a root sum.
        # At k=n the phase from the sampled horizontal pattern can matter.
        assert all(k%n!=0 for k in range(1,n))
        total+=1
    assert wrong>0
    print(total,'mode/grid pairs;',wrong,'invisible despite n>m')
if __name__=='__main__':
    budget()
    aliases()
