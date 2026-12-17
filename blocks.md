# A finite observation estimate and the bad-block argument

Use [the theorem notation](theorem.md) and the uniform growth exponent $K>0$ in [compactness.md](compactness.md). Set
$$
 \alpha=\mu/4,\qquad \sigma=\mu/2,\qquad
 q_*=\alpha/(K+\alpha),\qquad \eta_n=\tfrac12 q_* n^{-3/2}.
$$

## Approximation

Define $d_n$ by computing the first $n$ label moments using the projected first temperature, with the same weights $2^{-k}$, for arbitrary times. Uniformly for a pair of times $s,t$,
$$
 d_n(s,t)\le d(s,t)+\frac{4B}{\gamma n^2},\qquad
 d(s,t)\le d_n(s,t)+\frac{4B}{\gamma n^2}+2^{1-n}.
$$
Indeed each temperature tail has $L^2$ norm at most $B/n^2$, and passing to the $k$-th phase costs at most $k/\gamma$ times that in $L^1$. Use $\sum k2^{-k}=2$ and a bound of two for the difference of unimodular numbers. In particular $O_j^{[n]}\le O_j+4B/(\gamma n^2)$, with no sampling error in this direction. For all sufficiently large $n$ this addition is less than $\eta_n/2$.

## Good blocks

For all sufficiently large integers $n$ the following holds uniformly for the whole trajectory class and integer starting times $a$. Let
$$
 C_{a,n}=\sum_{j=a}^{a+n-1}O_j^{[n]},
 \qquad R_{a,n}=\max_{0\le l\le n^2,\ l\in\mathbb Z}
 \|\Pi_n\xi(a+l/n)\|_2.
$$
Then
$$
 C_{a,n}\le n^{-1/2}\quad\Longrightarrow\quad
 D(a+n)\le e^{-\alpha n}D(a)+e^{n^2}R_{a,n}. \tag{1}
$$

The large observation constant is not intended as a useful error estimate. For a proof, suppose the implication fails along a sequence $n\to\infty$. Translate each start to 0 (an integer). Let $\tau_n\in[0,n]$ maximize $e^{\sigma t}D(t)$. We have $D(0)>0$ by forward uniqueness, since $D(n)>0$. Thus
$$
 e^{(\sigma+K)\tau_n} D(0)
 \ge e^{\sigma\tau_n}D(\tau_n)
 \ge e^{\sigma n}D(n)
 > e^{(\sigma-\alpha)n}D(0).
$$
So $\tau_n\to\infty$. Shift the origin to $\tau_n$ and divide both differences by $D(\tau_n)$; do **not** rescale the base solutions. The scaled norm at time zero is one, and at any $s\in[-\tau_n,0]$ is at most $e^{-\sigma s}$. At original sample times in that interval after shifting, the observed scaled difference has norm bounded by
$$
 R_{0,n}/D(\tau_n)\le R_{0,n}/D(n)<e^{-n^2}
$$
because $D(\tau_n)\ge e^{\sigma(n-\tau_n)}D(n)$.

Use [compactness](compactness.md) to extract smooth ancient limits of base fields and scaled differences. For the latter, every fixed spatial Fourier mode of the temperature difference vanishes at each limiting time: for large $n$ it is observed, with a sample from the past within $1/n$ of that time, and time derivatives are locally bounded. This also works at time zero if the maximum is not a sample. Thus the scaled limiting temperature difference is zero. The unscaled one also vanishes, since $D(\tau_n)$ was bounded above by the base bounds. Write $\theta$ for the common base temperature and $U$ for the limit of the midpoint velocities.


The distribution of $S=z-\theta/\gamma\bmod 2\pi$ is stationary. Indeed **any two** sample times of the first solution in the original block have $d_n$-distance at most $C_{0,n}$ by chaining through common integer endpoints. Approximation therefore makes their full distance tend to zero. For any two fixed limiting times take preceding sample times as above. By smooth convergence the corresponding moments converge for every fixed $k$; the limit moments are equal. This is where the total oscillation bound, not just agreement between the two ends of each unit interval, matters.

Pass to the base scalar equation and the scaled difference equations. The limiting scaled velocity $v$ satisfies
$$
 S_t+U\cdot\nabla S=\kappa\Delta S,\quad
 v\cdot\nabla S=0,\quad
 v_t+U\cdot\nabla v+v\cdot\nabla U+\nabla\pi=\nu\Delta v-\mu v .
$$
Both vector fields are solenoidal. By smoothing $\|v(s)\|_\infty\le C e^{-\sigma s}$, and $v$ is analytic in space. The [ancient-mode result](decay.md) forces $v=0$ since $\sigma<\mu$, contradicting unit scaled norm at time zero. This proves (1).


## Completing the proof

Fix a sufficiently large $n$ and the sampling equality from the theorem. By approximation either hypothesis gives the strict bound with $\eta_n$ for the sampled oscillations. It still holds along some sequence of past intervals ending at any fixed integer $b\le0$ with length an integer multiple $mn$ of $n$ and $m\to\infty$. In fact one can add or delete at most $2|b|+2n$ unit intervals to make this change along a liminf sequence; each costs at most two.

Partition each such interval into $m$ consecutive blocks of length $n$. The fraction $q$ failing the oscillation condition in (1) is at most
$$
 q\le n^{3/2}\frac1{mn}\sum_{j=b-mn}^{b-1}O_j^{[n]} < q_*/2
$$
along the sequence, after dropping finitely many terms. On good blocks the observation error is zero, so use the contraction in (1); on all other blocks use absolute growth. The product gives
$$
 D(b)\le D(b-mn)\exp\{mn[-\alpha+q(K+\alpha)]\}
 \le 2B e^{-mn\alpha/2}.
$$
Let $m\to\infty$. We have equality at each nonpositive integer, and hence at every real time by forward uniqueness. In particular this proof does not use well-posed evolution backward from sampled data.
