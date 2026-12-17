# Finite temperature samples near a stationary label law

This is a partial solution of [PC-90220](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90220). It builds on our [problem proposal #2248](https://github.com/OpenRSI-Foundation/physics-commons/issues/2248), especially its [projection identity](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/bf9b13e7c3d4b51d65d72c731b648d5ca322fdc7/charney/transport.md). The earlier argument needed all-time observations, no critical points and a bounded distribution density in its stationary-law case. Here we allow arbitrarily singular level densities, a strictly positive tolerance for average temporal variation, and just finitely many sampled spatial modes per unit time. We do **not** obtain uniqueness for all bounded trajectories. The cutoffs depend on the bound and are not effective.

## Setting

Use coordinates $(x,z)$ of period $2\pi$, normalized area $dm$, and $e_z=(0,1)$. For fixed $\nu,\mu,\kappa,\beta,\gamma>0$ consider smooth real solutions, with velocity and temperature fluctuation mean zero:
$$
 u_t+u\cdot\nabla u+\nabla p=\nu\Delta u-\mu u+\beta\theta e_z,\qquad \nabla\cdot u=0,
 \qquad
 \theta_t+u\cdot\nabla\theta=\kappa\Delta\theta+\gamma u\cdot e_z .
$$
Assume they exist for all real times with $\|u\|_{H^2}+\|\theta\|_{H^2}\le B<\infty$ uniformly. The Sobolev norm uses weights $(1+|k|^2)^2$ on squared Fourier coefficients. For two such solutions define
$$
 w=u_1-u_2,\qquad \xi=\theta_1-\theta_2,\qquad
 D(t)=(\|w(t)\|_2^2+\|\xi(t)\|_2^2)^{1/2}
$$
using spatial $L^2(dm)$.

For the **first** solution use the distribution $M(t)$ of
$S=z-\theta_1/\gamma\bmod 2\pi$ under $dm$. This is a spatial law at a particular time, not an ensemble. Use its moments $m_k(t)=\int e^{ik S}dm$ and the distance
$$
 d(s,t)=\sum_{k\ge1}2^{-k}|m_k(s)-m_k(t)|,\quad
 O_j=\max_{s,t\in[j,j+1]} d(s,t),\qquad j\in\mathbb Z.
$$
This is the pullback of a metric on probability measures: complex conjugation gives the negative modes and trigonometric polynomials are uniformly dense. In particular an oscillation can vanish for a continuously changing *field*.

For an integer $n\ge1$ let $\Pi_n$ be projection on $|k|\le n$ in the spatial Fourier series, and $G_{j,n}=\{j+l/n:0\le l\le n,\ l\in\mathbb Z\}$. Define $O_j^{[n]}$ by using $\Pi_n\theta_1$ in the moments, retaining just $1\le k\le n$ in $d$, and maximizing over $s,t\in G_{j,n}$. These integrals are prescribed functions of finitely many observed numbers. No velocity is used.

## Result

For each parameter choice and $B$, for **all sufficiently large integers** $n$ there is a number $\eta_n>0$ such that the following holds. Suppose
$$
 \Pi_n\xi(t)=0\quad(t\in n^{-1}\mathbb Z,\ t\le0).
$$
If either
$$
\liminf_{J\to\infty}\frac1J\sum_{j=-J}^{-1}O_j^{[n]}<\eta_n
\quad\text{or}\quad
\liminf_{J\to\infty}\frac1J\sum_{j=-J}^{-1}O_j<\eta_n/2 ,
$$
then the two solutions agree identically.


In particular, **in the original problem with identical temperatures**, no a priori numerical bound on the trajectories is needed if the lower average of $O_j$ is zero. This holds for a time-independent law with no density assumption, or if the law has a weak limit as $t\to-\infty$ (all fixed coefficients then converge and the tail is uniformly summable). Rare large excursions are allowed. A counterexample to PC-90220 must have strictly positive lower average oscillation. The theorem is about equality for solutions of the coupled equations; it makes no assertion about convergence of a nudging algorithm.

## Proof structure

1. [Compactness](compactness.md) supplies uniform regularity for the base trajectories, a growth rate $K$ for differences and smoothing for normalized differences. All are uniform under time shifts.
2. [Level geometry](geometry.md) and [dissipation](decay.md) exclude a nonzero ancient tangent difference growing slower than $e^{\mu |t|}$ in the past of a stationary label law. No distribution density or regular foliation is assumed.
3. [The observation estimate and the long-time argument](blocks.md) use steps 1–2 to prove the result, including the passage to *finite* modes and time samples and the tolerance for bad time intervals.


## Alternative with point thermometers

The result also holds with $\Pi_n\xi(t)=0$ replaced by $\xi(t)=0$ on the periodic $n$ by $n$ grid $(2\pi a/n,2\pi b/n)$, $0\le a,b<n$, at those same times. In this version $O_j^{[n]}$ uses the average of $e^{ik(z-\theta_1/\gamma)}$ over the grid **instead** of integrating the phase of a projected temperature. One may still use the full-law alternative with $O_j$. The threshold and all large enough $n$ work simultaneously for the two schemes. See [the grid proof](grid.md).


## Uniform tolerance and stability

As [proved separately](stability.md), there are $n_0,\eta>0$ (with $n_0$ an integer) depending only on the parameters and $B$ such that the **same** $\eta$ may replace $\eta_n$ simultaneously at every resolution $n\ge n_0$ in either version. Under a stronger bound on all past suffixes, we also give a conditional Lipschitz estimate for the current state difference in terms of the temperature sample errors, uniform in the resolution above this cutoff.
