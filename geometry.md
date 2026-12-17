# Globalizing a tangential field across critical levels

Use the probability area $dm$ of [the theorem](theorem.md). Work for $t\le0$ with smooth fields analytic in the spatial variables at each time. Use a circle map $S=z+\varphi(x,z,t)\bmod 2\pi$ with periodic real $\varphi$, and write
$$
 g=\nabla S,\quad A=|g|^2,\quad H=\Delta S,\qquad b=Jg,\quad J(a,b)=(-b,a).
$$
These derivatives use any real lift. Assume
$$
 S_t+U\cdot g=\kappa H,\qquad \nabla\cdot U=0,
 \qquad S_*dm\text{ is independent of time}.
$$
Assume also that the spatial slices of $\varphi$ are precompact in $C^2$ with all limits real analytic, as [proved for the application](compactness.md). We prove:

* At every time and every label there is a point of that label where $|g|$ is bounded below by a fixed positive constant.
* Every smooth divergence-free vector field $w$, analytic in space, with $w\cdot g=0$ is globally $w=f(S,t)b$ for a **single smooth periodic** scalar $f(s,t)$. In particular $\|f(\cdot,t)\|_\infty\le C\|w(\cdot,t)\|_\infty$.

These are not consequences of connected fibers; we do not assume such connectedness.

## Step 1. Constant flux and regular representatives

Write $d\lambda=ds/(2\pi)$ for uniform probability on the label circle. For every smooth periodic $\psi$,
$$
0=\frac d{dt}\int\psi(S)\,dm=-\kappa\int\psi''(S) A\,dm .
$$
Thus by Fourier uniqueness $S_*(A\,dm)=P(t)d\lambda$ with $P=\int A\,dm$. We have $1\le P\le C$: use the mean vertical derivative 1 and precompactness. This constant-density identity for the *weighted* distribution holds also for each spatial limit by continuity.

Suppose that at a fixed slice (possibly such a limit) all points of $S=s_0$ are critical. This fiber $F$ is nonempty by degree one on each vertical circle, and has zero area: for every fixed $x$, the restriction to the vertical circle is real analytic and nonconstant, so the level set there is finite. For small $\delta$ take a Lipschitz cutoff $\chi$ equal to one within distance $\delta$ of $F$, supported within distance $2\delta$, with gradient bounded by $2/\delta$. On its support $|g|\le C\delta$ by the bounded Hessian. Choose a smooth nonnegative bump $\rho$ about $s_0$ of mass one against $\lambda$, so narrow that its pullback is supported where $\chi=1$ (compactness). A periodic primitive $G$ of $\rho-1$ can be chosen with $|G|\le4\pi$, uniformly in this choice. Then
$$
 P=\int\chi\,\rho(S) A\,dm=\int\chi A\,dm-\int G(S)\operatorname{div}(\chi g)\,dm .
$$
The divergence is uniformly bounded on the shrinking tube and zero outside. Its support has area tending to zero, contradicting $P\ge1$. This argument does not divide by the gradient.

Uniformity follows by taking a sequence of slices and labels for which the maximum gradient on that fiber tends to zero. Extract a convergent subsequence for both. At a regular representative of the limiting label, take a short transverse segment where a directional derivative is bounded away from zero and the limiting label is strictly between the endpoint values in a local lift. The same holds for all sufficiently late members of the sequence, a contradiction.


## Step 2. Critical sets are at most countable for almost every time

Let $M$ be the common unweighted label law. The set $E$ of labels $s$ with
$$
 \limsup_{\epsilon\downarrow0} M((s-\epsilon,s+\epsilon))/\epsilon=\infty
$$
has Lebesgue measure zero. Indeed, for any large $K$ cover these points by arbitrarily short arcs with mass greater than $K$ times their radius. In any finite subcover of a compact subset, greedily taking a longest arc and discarding intersecting ones produces disjoint arcs whose triples cover the subset. Its length is at most $6/K$. Use inner regularity (the set is measurable by using rational radii and open arcs). Any critical point with rank-one spatial Hessian has its value in $E$: in orthogonal coordinates its label change is bounded by $C(x^2+(|x|+|z|)^3)$, so the preimage of that arc contains a rectangle with sides comparable to $\epsilon^{1/2}$ and $\epsilon^{1/3}$.


At each spatial critical point use the order $k\ge2$ of the first nonzero derivative of positive order. It is finite by spatial analyticity and degree one. Choose a unit direction $v$ from a fixed countable dense set with $\partial_v^k S\ne0$. In coordinates $(X,Y)$ along $v$ and its perpendicular, the equation $\partial_v^{k-1} S=0$ gives a smooth graph $X=h(Y,t)$ locally by the implicit function theorem; for each fixed $t$ it is analytic in $Y$. Work in open boxes and shrink so $\partial_v^k S$ never vanishes. For each $k,v$ countably many such graph charts suffice, by second countability applied to the regular graph locus. Use $t<0$ for this step.

In one chart and one time slice, restrict all derivatives of orders 1 through $k-1$ to the graph. Unless they vanish identically on the connected $Y$ interval their common zero set is countable by one-variable analyticity. It remains to rule out the identically vanishing case outside a null set of times.

Fix one $Y_0$ in the chart, with parameter domain a product of intervals in $Y,t$. At any time when the whole graph segment has order $k$, the symmetric spatial tensor $\nabla^k S$ there annihilates the tangent in any slot, by differentiating the vanishing derivatives of order $k-1$ along the segment. It is a nonzero multiple of the $k$-th power of a normal covector, nonzero on $v$. Therefore at $(h(Y_0,t),Y_0)$,
$$
 \frac d{dt}\left[(\partial_v^{k-2}S)(h(Y_0,t),Y_0,t)\right]
   =\kappa\,\partial_v^{k-2}\Delta S\ne0 .
$$
The graph-motion term uses a derivative of order $k-1$ and vanishes. All differentiated advection terms vanish for the same reason (orders 1 through $k-1$). Nonvanishing on the right follows by tracing two slots of the normal power.


For $k>2$ the differentiated quantity on the left vanishes at all the indicated times, so they are isolated zeros. For $k=2$ its value lies in $E$ modulo $2\pi$, by the rank-one Hessian test. Where its derivative is nonzero, this smooth function of time is locally invertible with locally Lipschitz inverse. Countably many such intervals suffice, so those times also form a null set. Taking the countable union of exceptions proves the assertion. We have not assumed a critical curve differentiably persists to neighboring times.

## Step 3. One scalar multiplier

Fix a time from Step 2. On the regular set define $a=w\cdot b/A$, so $w=a b$. Since the two fields are divergence free, $b\cdot\nabla a=0$. Locally $a$ is therefore a real analytic function of the level coordinate, by analytic submersion coordinates. To see that these functions do not depend on the branch, lift everything to the plane, with label $\widetilde S=z+\varphi$. The removed critical set in the plane is countable. Any two remaining points are joined in its complement by a broken line: choose the intermediate point off all lines from either endpoint through any removed point.

Along this path take a finite chain of overlapping flow boxes with level images open intervals. On successive overlaps the level functions agree on an open subinterval. They glue to one real analytic function on the union of the intervals: at each step the intersection of two real intervals is connected, so the identity theorem applies on the entire intersection. In particular, points with equal real lifted label give equal $a$. Every real label has a regular representative by Step 1 and vertical translations; these values therefore define one analytic function of the real label. Translating by a vertical period makes it periodic.


At every time including zero, near each label choose a regular local section varying smoothly in time and label, possible by Step 1. Pull $w\cdot b/A$ back to these sections. On overlaps the smooth functions agree by the dense set of times treated above. They define a smooth $f$ on the label circle times the time interval. The equality $w=f(S,t)b$ extends first by spatial continuity at the countable exceptional points at good times and then by time continuity everywhere. Evaluating at the uniformly regular representatives proves the claimed sup bound. In particular this argument never requires extending the quotient by taking limits along a singular branch.
