# Point values in place of Fourier observations

[The same result](theorem.md) holds with a finite regular array of thermometers. Use the modified oscillation defined there and in (1) of [blocks.md](blocks.md) take $R_{a,n}$ as the maximum **absolute** temperature difference over sampled points and times. Here are all necessary changes to the proof.

For a spatial $C^2$ periodic function $F$ the discrepancy between the normalized area average and the grid average is at most
$$
 \frac{\pi^2}{3n^2}
 \big(\|\partial_{xx} F\|_\infty+\|\partial_{zz} F\|_\infty\big).
$$
In one variable integrate Taylor's formula over mesh cells centered at each sample. The linear term integrates to zero, and the quadratic remainder costs at most $(2\pi/n)^2\|F''\|_\infty/24$. Telescope the two coordinate averages, each a contraction. The displayed bound allows slack. This works for complex values as well.

Apply this with $F=e^{ikS}$, which is single-valued. Each second derivative in the bound is at most $C(k+k^2)$ uniformly by [base regularity](compactness.md). Since $\sum_{k\ge1}2^{-k}(k+k^2)=8$, replace $4B/(\gamma n^2)$ in the distance comparisons by $C'/n^2$, still $o(\eta_n)$. The high label tail is unchanged. In the contradiction argument for (1), each fixed space-time point is approached by a sampled grid point at a preceding sample time. The entire normalized temperature difference at such samples has modulus less than $e^{-n^2}$, so smooth compactness makes its limit vanish. The rest of both arguments is unchanged.

### Why the resolution cannot simply be arbitrary

For a positive integer $m$, take
$$
 \theta=\gamma A\sin(mx),\qquad u=\kappa m^2 A\sin(mx)e_z,\qquad
 \beta\gamma=\kappa m^2(\nu m^2+\mu).
$$
With constant pressure this is a steady solution: the advective derivatives vanish, and both linear balances are exact. At $n=m$ the point values agree with zero on the entire grid for all time, even though amplitude $A\ne0$ is allowed, and either label law is stationary. The Fourier scheme with $n<m$ also misses that mode. This example from the [onset family in #2248](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/bf9b13e7c3d4b51d65d72c731b648d5ca322fdc7/charney/band.md) varies the parameters when $m$ varies and does not contradict the result for fixed parameters and sufficiently large $n$.

A second essential restriction is the past history. Even full spatial temperature measurements equal to zero for all future times cannot distinguish $u=0$ from a decaying horizontal shear $u=(A e^{-(\nu m^2+\mu)t}\sin(mz),0)$ with $\theta=0$. The latter solves the equations but grows without bound in the past.
