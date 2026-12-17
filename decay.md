# No slowly growing ancient tangent mode

Suppose the assumptions in [geometry.md](geometry.md) hold. Keep its notation. Let $w$ additionally solve the linear equation
$$
 (\partial_t+U\cdot\nabla)w+w\cdot\nabla U+\nabla\pi
    =\nu\Delta w-\mu w .
$$
Assume $\|w(t)\|_\infty\le C e^{-\sigma t}$ for $t\le0$ with $\sigma<\mu$. We prove $w=0$. Nothing below requires $U$ to solve a closed momentum equation. It is important that it transports $S$ and is divergence free.

By the geometric lemma $w=f(S,t)b$ globally, with a smooth periodic $f$ and the same growth estimate on its sup norm. Use $\partial=\partial_t+U\cdot\nabla$ and $\zeta=\partial_x w_z-\partial_z w_x=f'(S)A+f(S)H$; primes denote derivatives in the label. By incompressibility $-J(\nabla U)^T=(\nabla U)J$. Thus
$$
 \partial b=b\cdot\nabla U+\kappa J\nabla H,\qquad
 \partial(\eta(S)b)=\eta(S)b\cdot\nabla U+\kappa J\nabla(\eta(S) H)
$$
for each smooth real periodic test $\eta$ independent of time.

Differentiate $\int w\cdot\eta(S)b\,dm=P\int f\eta\,d\lambda$, where $S_*(A\,dm)=P(t)d\lambda$ by the stationary-law calculation. Incompressibility allows material differentiation under the spatial integral. The two stretching terms cancel pointwise since $w=f b$. The pressure pairs to zero against $\eta(S)b$, and $\Delta w=J\nabla\zeta$. Using $\int w\cdot J\nabla h\,dm=-\int\zeta h\,dm$ gives
$$
 \int \eta\,\partial_t(Pf)\,d\lambda
 =-\nu\int\zeta\,[\eta'(S)A+r\eta(S)H]\,dm-\mu P\int f\eta\,d\lambda,
 \qquad r=1+\kappa/\nu.
$$
The equation holds at a fixed time for every $C^1$ test by approximation. Choose $\eta=|P f|^{r-1}P f$ at that time and put $p=r+1$. Since $P$ is spatially constant, this gives directly
$$
 \frac1p\frac d{dt}\int |P f|^p\,d\lambda
 =-\nu r P^r\int |f(S,t)|^{r-1}\zeta^2\,dm
   -\mu\int |P f|^p\,d\lambda .
$$
It is the product $Pf$, not $f$, inside the time derivative. Zeros of $f$ require no division and there are no surface terms at critical values. Consequently for $s<t\le0$,
$$
 \|P(t)f(\cdot,t)\|_{L^p(d\lambda)}
 \le e^{-\mu(t-s)}\|P(s)f(\cdot,s)\|_{L^p(d\lambda)}
 \le C e^{-\mu t+(\mu-\sigma)s}.
$$
Send $s\to-\infty$. This proves the claim. This is the special constant-in-label case of the projection from #2248, now justified on the entire singular foliation for an ancient linear mode.
