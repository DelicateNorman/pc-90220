# Uniform smoothing and normalization

Use [the setting and notation here](theorem.md). The estimates also apply on ancient intervals $(-\infty,0]$, with one-sided derivatives at the endpoint.

## Base fields

As in the [proposal's analytic estimate](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/bf9b13e7c3d4b51d65d72c731b648d5ca322fdc7/charney/propagation.md), apply the Leray projection to remove pressure. Write $Y=(u,\theta)$ and
$$
 Z_R(t)=\sum_{k\in\mathbb Z^2}e^{(t-t_0)\min(|k|,R)}|\widehat Y(k,t)|,\qquad t_0\le t\le t_0+1.
$$
Use the sum of component moduli. At $t_0$ this is bounded uniformly by Cauchy–Schwarz since $\sum_k(1+|k|^2)^{-2}<\infty$. The nonlinear terms are divergences of products; the linear terms apart from the diagonal heat operators and the pressure are zeroth order. The projection matrices are uniformly bounded. The exponential weight is submultiplicative, and for $0<h\le1$,
$$
 (1+|k|)e^{h|k|-h\min(\nu,\kappa)|k|^2}\le C h^{-1/2}
$$
by completing a square (omit the derivative and the right side can be $C$). The Fourier heat formula from $t_0$ therefore yields
$$
 Z_R(t)\le C(1+B)+C\int_{t_0}^t(t-s)^{-1/2}(Z_R(s)+Z_R(s)^2)\,ds .
$$
For finite $R$ these norms are continuous. Set $M=2C(1+B)$ with $C\ge1$. Choose $a\in(0,1)$ with $2C\sqrt a(M+M^2)<M/2$. A first crossing of $M$ before or at $t_0+a$ is impossible. Sending $R\to\infty$ at that time and varying $t_0$ gives a uniform exponential Fourier moment of radius $a$ at all times.

Consequently every spatial derivative is bounded, and at every time the fields are real analytic in space by absolute convergence on a smaller complex strip. The projected equations also bound all time derivatives in every Sobolev norm by induction: each time differentiation uses at most two more spatial derivatives on factors already controlled, and the projection is bounded on all such spaces. Thus time translates have smoothly convergent subsequences on compact intervals, by spatial Sobolev embedding, Arzelà–Ascoli and diagonal selection. Uniform spatial analyticity passes to limits by finite Fourier sums.

## Absolute growth

Let $U=(u_1+u_2)/2$ and $\Theta=(\theta_1+\theta_2)/2$. With pressure difference $\pi$ the equations for $w,\xi$ are
$$
\begin{aligned}
 w_t+U\cdot\nabla w+w\cdot\nabla U+\nabla\pi&=\nu\Delta w-\mu w+\beta\xi e_z,\\
 \xi_t+U\cdot\nabla\xi+w\cdot\nabla\Theta&=\kappa\Delta\xi+\gamma w\cdot e_z .
\end{aligned}
$$
The difference fields may be divided by any common positive constant while keeping these coefficients. Advection by $U$ drops from the $L^2$ test, as does pressure. Hence
$$
 D(t)\le e^{K(t-s)} D(s),\quad t\ge s,
$$
where $K$ can be taken as $\beta+\gamma$ plus uniform sup bounds for $|\nabla U|,|\nabla\Theta|$ (matrix norm Frobenius). This uses $2ab\le a^2+b^2$ and drops the favorable dissipation. It implies forward uniqueness at zero distance.


## Normalized differences

Suppose a sequence of differences rescaled as above is defined on $[-T_i,0]$ with $T_i\to\infty$ and bounded in $L^2$ uniformly on each fixed compact time interval for large $i$. There is no assumption of a uniform $H^2$ bound *after* normalization. Nevertheless these fields are precompact in smooth norms locally in time up to zero.

Indeed let $E_m$ be the sum of squared norms of spatial derivatives through order $m$ of the scaled pair. Differentiate, pair and integrate. The top advective terms still vanish. In every remaining product at most $m$ derivatives hit the scaled pair, and all coefficient derivatives through order $m+1$ are bounded. Pressure drops out at every order. Thus
$$
 E_m'+c_m E_{m+1}\le C_m E_m,\qquad c_m>0 .
$$
Here the missing zeroth order part of the dissipative norm is paid on the right. A bound on $E_m$ on $[-T-1,0]$ bounds the integral of $E_{m+1}$ there. There is a time in $[-T-1,-T]$ at which $E_{m+1}$ has that bound; propagate it by the next inequality. Induct for every fixed $m,T$. Time derivatives and compactness follow as for the base fields. Pressures, if needed, are recovered up to functions of time by applying the complementary projection.


For spatial analyticity of the scaled limits, apply the exponential argument directly to the limiting linear system. It has analytic coefficients $U,\Theta$ with exponential Fourier moments uniformly bounded by $M$ at radius $a$. All first-order products are divergences, since both $w$ and $U$ are solenoidal. In a time window of length $h\le a$ the weighted norm of the limiting pair satisfies
$$
 Z_R(t)\le C Z_R(t_0)+C(1+M)\int_{t_0}^t(t-s)^{-1/2}Z_R(s)\,ds .
$$
Choose $h$ with $2C(1+M)\sqrt h<1/2$, take suprema, absorb, and let $R\to\infty$ at the right endpoint. The finite initial norm follows from the preceding unweighted smoothing. The estimate does not require a uniform absolute bound back to time $-\infty$.

One further consequence will be used. If a limiting ancient scaled pair has $D(t)\le e^{-\sigma t}$ for $t\le0$ ($\sigma>0$), its spatial sup norm is at most $C e^{-\sigma t}$. Indeed repeat the $E_m$ argument just for $m=1,2$ on $[t-2,t]$ with starting $E_0\le e^{-2\sigma(t-2)}$, then embed $H^2$ into $C^0$. All constants are independent of $t$.
