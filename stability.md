# Fixed tolerance at all finer resolutions; observation errors

Here are two strengthenings of [the theorem](theorem.md). They avoid any need to make the variation tolerance converge to zero when the sampling becomes finer.

### Independent choices of block length and resolution

Keep $n$ as the **block length** in the proof of [the estimate (1)](blocks.md), but let $N\ge n$ be any integer **resolution**. Use $O_j^{[N]}$ throughout the block and in the data, sample every $1/N$ time units (including both endpoints), and use either the modes through $N$ or the $N$ by $N$ grid as in [grid.md](grid.md). Denote the resulting error maximum by $R_{a,n;N}$. Then for all sufficiently large $n$, simultaneously for every $N\ge n$ and both schemes,
$$
 \sum_{j=a}^{a+n-1}O_j^{[N]}\le n^{-1/2}
 \quad\Longrightarrow\quad
 D(a+n)\le e^{-\alpha n}D(a)+e^{n^2}R_{a,n;N}.
$$

Indeed a failure gives $n_i\to\infty$, $N_i\ge n_i$ and, after selection, a single failing scheme. The maximizing time uses $n_i$, as does the normalized sample error bound $e^{-n_i^2}$. Sample spacing is at most $1/n_i$, all fixed modes are eventually retained (or grid points approach every location), the error in the distance comparison is at most $C/n_i^2+2^{1-n_i}$, and the summed sampled oscillation still tends to zero. These are all uses of resolution in the compactness proof. The contradiction is identical.

Fix any one such $n$ large enough also for $C/n^2<\eta_n/2$ with both approximation constants, and put $\eta=\eta_n$. For data at **any** resolution $N\ge n$, the lower-average hypotheses in the theorem can thus use $\eta$ for $O_j^{[N]}$ or $\eta/2$ for $O_j$. The proof with bad blocks uses only their fixed length $n$ and unchanged cost cutoff $n^{-1/2}$.

### A stability estimate with a stronger past condition

Take $N\ge n$ as above. No equality of observed temperatures is required. Suppose for some $H_0\ge0$ and every integer $k\ge1$,
$$
 \sum_{j=-kn}^{-1}O_j^{[N]}\le H_0+\eta k n .
$$
It suffices to have the same bounds with the full $O_j$ and $\eta/2$. This is a bound on **every suffix ending at zero**, stronger than a liminf. In particular $H_0=0$ works when the first law is stationary. Set
$$
 C_0=\exp\big((K+\alpha)n^{3/2}H_0\big).
$$
The number of bad blocks among the most recent $k$ is at most $\sqrt n H_0+k q_*/2$, by their cost. Thus the product of the homogeneous growth factors back through those $k$ blocks is bounded by $C_0 e^{-k n\alpha/2}$, including the empty product. Iterating the observation estimate on good blocks and absolute growth on bad ones gives for every $m\ge1$
$$
 D(0)\le C_0 e^{-m n\alpha/2}D(-mn)
   + C_0 e^{n^2}\sum_{j=1}^m e^{-(j-1)n\alpha/2} R_{-jn,n;N}.
$$
Indeed the error at the output of block $j$ from the end is multiplied by precisely the factors on the last $j-1$ blocks. Adding a nonnegative observation error on a bad block is harmless. Sending $m$ to infinity bounds $D(0)$ by
$$
 \frac{C_0 e^{n^2}}{1-e^{-n\alpha/2}}\sup_{j\ge1} R_{-jn,n;N}.
$$
This is a conditional Lipschitz estimate comparing actual bounded solutions. It neither identifies an effective resolution nor controls a numerical assimilation scheme. A liminf hypothesis by itself was not used to estimate the error sum.
