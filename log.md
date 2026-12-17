# Work log (17 December 2026 UTC)

15:03–15:05. Refreshed the expert problem, #2248, the accepted-solutions catalog and GitHub search for PC-90220. No earlier solution found. The proposal's moving level weight is sign-indefinite. Tried a direct L1 bound on the projected equation: a mixed normal derivative term has no evident sign. Switched to rigidity of limits with a stationary label law.

15:05–15:07. Critical levels: use the order of the first nonzero spatial Taylor coefficient and the scalar equation. A rank-one quadratic arc moves its critical value through a fixed null set; at higher order differentiate the heat equation. On a generic slice only countably many critical points remain, so analytic continuation can rejoin the branches. A cutoff near a wholly critical level contradicts the positive constant flux. The original bounded-density restriction is unnecessary for this step.

15:07. A block argument: normalize both differences at a maximum of an exponentially weighted norm. This allows only sampled low temperature modes, not even full observations, in a finite-block estimate. Work below uses the sign of the damping, not a small Rayleigh number. Pending checks: singular arcs, winding, preservation of the full regularity under normalization, bookkeeping for bad blocks, and the actual observation threshold.

15:08–15:14. Wrote theorem.md, compactness.md, geometry.md, decay.md, blocks.md, grid.md. A bound on the unscaled solutions is not a bound on their normalized differences; included the two-step Sobolev regularization and separate analytic smoothing of the limiting equation. Used the sampled total oscillation across adjacent windows rather than just endpoint differences (an oscillatory path could return exactly each time). Added finite point measurements using a periodic midpoint estimate and a parameter-dependent aliasing example. Checked Fossella et al. on what the original measurement-grid idea asks and Farhat et al. on the plate geometry and large-Prandtl assumption.


15:14–15:16. Ran projection.py in 160 and 224 bits with different periodic quadratures. The nondimensional scalar jets have time-varying flux even when the distribution is uniform. Reversing the stretching sign and omitting the flux derivative both fail. Ran orders.py: the moving-section derivative agrees with the trace of the normal tensor at all tested orders. An isolated harmonic critical point explicitly defeats the same reasoning without the arc hypothesis. The contradiction argument also works with resolution higher than block length. Keep these independent to avoid shrinking the oscillation tolerance at arbitrarily fine resolution.


15:16–15:19. Separated the fixed block length from a possibly finer measurement grid, iterated the error version on suffixes, and checked the weights by exhaustive finite enumeration in blocks.py. Rechecked all the limit powers and both regularity passages: first $L^2$ to smooth local compactness, then analyticity of the limiting difference, not just the unscaled solutions. Checked the geometric argument without any global choice of level section: use local regular representatives on a chart and equality on a dense set of times. Built proof.pdf and inspected the first page and bounding boxes of all nine pages. No numerical checker is provided by the platform for PC-90220.


15:19–15:22. Checked the latest submission form, reviewed references and compared the results with our proposal. Saved selected tool output and source drafts with original UTC times. Optional PDF generation uses Python, Pandoc and pdfLaTeX. Reproduction commands (from this directory):

    python3 -B projection.py
    python3 -B orders.py
    python3 -B blocks.py
    python3 -B render.py

The first three outputs appear in check_output.txt. Neither these calculations nor the proof supplies a sampling cutoff. The arguments do not require a new initial profile with critical arcs to exist; the local examples are tests of particular identities, not complete trajectories.
