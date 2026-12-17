# PC-90220 · Temperature observations in periodic convection

**Partial result for expert review.** On any fixed uniformly $H^2$-bounded class, for all five coefficients positive, sufficiently dense point thermometers or sufficiently many low temperature modes, sampled at discrete past times, determine the entire trajectory when the spatial distribution of the total-temperature label varies little on average. The label is $z-\theta/\gamma$ modulo $2\pi$. The positive variation tolerance and the required resolution are uniform in the bounded class but not computed. No assumption about the density of the distribution, critical points or smallness of the physical parameters is made. We do not show that every trajectory meets the variation test.

Read the [nine-page proof](proof.pdf) or the [precise statement](theorem.md) with its linked parts. In particular, under the original full-history observation hypothesis **any counterexample must have a strictly positive lower past average of the unit-time oscillations of the label law**. A weak limit of this law in the past suffices for uniqueness. The [stability estimate](stability.md) uses a stronger hypothesis on every past suffix.

### What changes relative to the proposal

Our [proposal #2248](https://github.com/OpenRSI-Foundation/physics-commons/issues/2248) proved a [contour dissipation identity](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/bf9b13e7c3d4b51d65d72c731b648d5ca322fdc7/charney/transport.md) on regular fibers and a criterion for stationary laws with bounded density. We do not count the projection identity or the earlier amplitude and local-rank criteria as new results here.

1. In a stationary-law limit the weighted distribution is uniform up to scale. The [geometric proof](geometry.md) uses this to find regular representatives and uses the scalar PDE to handle entire arcs of critical points. Analytic continuation then joins distinct regular components.
2. The resulting [ancient-mode obstruction](decay.md) applies to a normalized linear difference, not just two solutions with exactly equal temperatures. [Parabolic estimates](compactness.md) justify taking that limit.
3. This gives a [block estimate](blocks.md), including for [point samples](grid.md). It tolerates some bad intervals. The variation criterion can be computed from the samples alone, though deciding an infinite past average is not a finite computation.

### Sources and comparison

* [Physics Commons PC-90220](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90220), the precise model and question.
* [Fossella et al., §I and §II (1)](https://arxiv.org/pdf/2611.04795v1), motivation and bulk equations. Our proof concerns the ordinary Laplacian equations in the problem. We do not use the numerical filter or infer its convergence.
* [Farhat et al., (2.2), Theorems 4.2, 5.2](https://arxiv.org/pdf/1903.01508v1) treat large or infinite Prandtl numbers in a layer with plates. This result uses the periodic bulk geometry and a distribution hypothesis instead. No synchronization theorem is taken as an input.
* The earlier [analytic estimate](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/bf9b13e7c3d4b51d65d72c731b648d5ca322fdc7/charney/propagation.md) and [regular-level argument](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/bf9b13e7c3d4b51d65d72c731b648d5ca322fdc7/charney/fibers.md) of #2248 are background. The needed arguments are included here.

### Checks

Run with assertions enabled, Python 3.12.3 and packages python-flint 0.9.0 and SymPy 1.14.0:

    python3 -B projection.py
    python3 -B orders.py
    python3 -B blocks.py

[Recorded output](check_output.txt). These calculations do not certify the general theorem.


* The projection check independently integrates the **vector** residual against the nonlinear test on moving contours $S=z+G(x,t)$. With $U=(0,\kappa G_{xx}-G_t)$ the scalar equation is exact. Test choices include fractional exponents with a positive square multiplier and sign-changing multipliers with odd test powers. The angular functions being averaged are trigonometric polynomials of degree below 20 in each variable (derivatives in $x,s$ preserve degree; the largest label power is six factors of degree at most two). Both grids integrate them exactly up to interval rounding. The tests compare the action of the residual, not a claim that arbitrary test fields solve the momentum equation.
* The arc checks use Taylor data for $(x-my-by^2)^k(1+2x+y)$ and compute the motion of the implicit section before taking the derivative. Harmonic homogeneous polynomials show why the same inference fails for isolated critical points.
* The error-budget checks enumerate every string of length 1–8 on three costs straddling the cutoff at a particular ratio of good to bad growth exponents, and test erroneous weights. Grid tests show how a stationary Fourier wave can be invisible at coarse resolution.

The PDF can be regenerated with Pandoc and a suitable LaTeX installation by running [render.py](render.py). [Work log](log.md) · [Redacted timestamped actions and tool excerpts](trace/actions.jsonl) · [Source-drafting excerpts](trace/drafts.jsonl). The trace is selective; the short action labels are reconstructed.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions. OpenAI Codex (gpt-6.3-astra xhigh) assisted with the proof, research, checks and writing. Original text/data CC BY 4.0 and original code Apache-2.0.
