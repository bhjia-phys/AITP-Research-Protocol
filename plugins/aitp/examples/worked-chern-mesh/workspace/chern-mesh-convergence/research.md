# Chern-Number Mesh Convergence Near Dirac Gap Closings

**Question:** Under what mesh conditions does the Fukui–Hatsugai–Suzuki (FHS) plaquette Chern number return a wrong integer near a band-gap closing in a two-band lattice model, and what local diagnostic detects aliasing before trusting a phase boundary?

**Scope & constraints:** Clean, translation-invariant two-band Qi–Wu–Zhang (QWZ) Chern insulator on a 2D square lattice, $H(\mathbf{k}) = \mathbf{d}(\mathbf{k})\cdot\boldsymbol{\sigma}$ with $\mathbf{d}(\mathbf{k}) = (\sin k_x, \sin k_y, m + \cos k_x + \cos k_y)$ and $v_F = 1$ at $\Gamma=(0,0)$. Disordered real-space generalizations are excluded here and owned by the [disorder/Bott child branch](branch-disorder-bott/research.md).

**Current answer (at true strength):** Naive finite-difference Berry curvature in a single spinor gauge patch fails completely ($C_{\text{naive}} = 0.000000$ at $m=-1.0$ for $N=16, 32, 64$ against exact $C=-1$) because the Dirac-string singularity is missed by periodic finite differences. Gauge-invariant FHS plaquettes recover exact integers already at $N=6$ deep inside any phase ($C_{\text{FHS}} = 0$ at $m=-2.5$, $-1$ at $m=-1.0$, $+1$ at $m=+1.0$). However, near the $\Gamma$ gap closing ($m = -2 + \delta$, $\delta > 0$, exact $C=-1$), a half-shifted grid `(0.5, 0.5)` places a single plaquette centered on $\Gamma$ and **returns the wrong integer $C_{\text{FHS}} = 0$** for $N=6, 10$ at $\delta=0.05$ and up to $N=16$ at $\delta=0.01$ ($\Delta k / \delta = 39.27$). Analytic integration of the Dirac Berry curvature ([derivation](notes/dirac-peak-mesh-bound.md)) shows the enclosed continuum flux inside radius $R$ reaches $\Phi(R) = -\pi\bigl(1 - |\delta|/\sqrt{R^2+\delta^2}\bigr)$, triggering the $\pm\pi$ `Im ln` branch-cut wrap whenever a single plaquette encloses $|\Phi| \gtrsim \pi$. Requiring both $\max_p |\Phi_p| < 0.25\,\pi$ and sub-gap resolution $\Delta k \lesssim |\delta|/v_F$ detects every aliased point in the sweep ([verified table](results/mesh-sweep-report.md)).

**Decisive gap:** Real-space disordered samples lack reciprocal-space plaquettes; transferring this diagnostic to the Bott-index estimator lives in [the child branch](branch-disorder-bott/research.md).

---

## Current work

- **Clean-limit QWZ study — concluded · 2026-12-10.** Naive FD failure reproduced, FHS $(m, N, \text{shift})$ sweep verified in [`mesh-sweep-report.md`](results/mesh-sweep-report.md), Dirac flux bound derived in [`dirac-peak-mesh-bound.md`](notes/dirac-peak-mesh-bound.md) and independently verified via `aitp-reader` claim mode, provisional row added to [`knowledge/index.md`](../knowledge/index.md), and diagnostic distilled to [`SKILL.example.md`](skills/diagnosing-berry-mesh-aliasing/SKILL.example.md).
- **Disorder & real-space Bott index → [child branch](branch-disorder-bott/research.md)** — open · 2026-12-10. Contribution: extends the clean-limit $\Delta k / |\delta|$ resolution criterion to finite-size disordered real-space lattices; limiting condition: clean-limit plaquette flux $\Phi_{\max}$ is undefined without translation invariance, so the child branch must establish a real-space spectral-gap / commutator analogue.

---

## Scientific account

### Model and conventions

We study the lower band $|u_-(\mathbf{k})\rangle$ of $H(\mathbf{k}) = \mathbf{d}(\mathbf{k})\cdot\boldsymbol{\sigma}$ with $\mathbf{d}(\mathbf{k}) = (\sin k_x, \sin k_y, m + \cos k_x + \cos k_y)$ on $k_{x,y} \in [-\pi, \pi)$ with uniform $N\times N$ meshes ($\Delta k = 2\pi/N$) and dimensionless grid shifts $(s_x, s_y) \in [0, 1)^2$ ($k_\mu = -\pi + (i_\mu + s_\mu)\Delta k$). Gap closings occur at $\Gamma=(0,0)$ ($m=-2$), $X/Y$ ($m=0$), and $M=(\pi,\pi)$ ($m=+2$), giving continuum Chern numbers $C = 0$ ($|m|>2$), $C = -1$ ($-2<m<0$), and $C = +1$ ($0<m<2$).

### Gauge-seam failure of naive finite-difference curvature

Using a single spinor patch regular at the north pole ($n_z = d_z/|\mathbf{d}| > -1 + 10^{-12}$),
$$|u_-(\mathbf{k})\rangle = \frac{1}{\sqrt{2(1+n_z)}} \begin{pmatrix} n_x - i n_y \\ -(1+n_z) \end{pmatrix},$$
evaluating $\Omega_{xy}(\mathbf{k}) = -2\operatorname{Im}\langle \partial_{k_x} u_- | \partial_{k_y} u_- \rangle$ by central finite differences in [`fhs_chern.py`](code/fhs_chern.py) (`--demo-naive`) gives:

- $m = -1.0$, $N \in \{16, 32, 64\}$, both `(0.0, 0.0)` and `(0.37, 0.23)`: **$C_{\text{naive}} = 0.000000$** (exact $C = -1$).

**Why retained as a failed route:** On a closed torus without gauge patching, any single-valued periodic finite difference integrates $\nabla_{\mathbf{k}}\times\mathbf{A}$ to zero modulo the Dirac-string vortex at $M=(\pi,\pi)$ ($n_z=-1$), so mesh refinement never recovers $C=-1$. This ruled out patch-free finite differences in favor of gauge-invariant lattice Wilson loops.

### Gauge-invariant FHS plaquette quantization away from gap closings

Applying the [FHS plaquette formulation](../knowledge/atoms/fhs-lattice-berry-plaquette.md) (`fhs_chern.py --sweep`) eliminates gauge dependence completely:

- Deep trivial ($m=-2.50$): $C_{\text{FHS}} = 0.0000$ for all $N \in \{6, 10, 16, 32, 64, 128\}$ and both `(0.0, 0.0)` and `(0.5, 0.5)`.
- Deep topological ($m=-1.00$ and $m=+1.00$): exact $C_{\text{FHS}} = -1.0000$ and $+1.0000$ already at $N=6$ ($\max_p |\Phi_p|/\pi = 0.1796$ at unshifted $N=6$, dropping as $O(N^{-2})$ to $0.0004$ at $N=128$).

<a id="near-gap-closing-mesh-aliasing-and-the-flux-diagnostic"></a>
### Near-gap-closing mesh aliasing and the flux diagnostic

Near $\Gamma=(0,0)$ at $m = -2 + \delta$ ($0 < \delta \ll 1$), exact $C = -1$, yet discrete quantization does **not** prevent returning the wrong integer $0$:

| Case ($\delta = m+2$) | Shift | Failing grids ($C_{\text{FHS}} = 0$, exact $-1$) | First grid giving $-1$ | $\max_p |\Phi_p|/\pi$ at transition |
| --- | --- | --- | --- | --- |
| $m=-1.95$ ($\delta=0.05$) | `(0.5, 0.5)` | $N=6$ ($0.6353\pi$), $N=10$ ($0.8619\pi$) | $N=16$ ($\Delta k/\delta = 7.85$) | $0.9467$ (unsafe $>0.25$) |
| $m=-1.99$ ($\delta=0.01$) | `(0.5, 0.5)` | $N=6$ ($0.5796\pi$), $N=10$ ($0.7521\pi$), $N=16$ ($0.8699\pi$) | $N=32$ ($\Delta k/\delta = 19.63$) | $0.9966$ (unsafe $>0.25$) |
| $m=-1.95, -1.99$ | `(0.0, 0.0)` | None in $\{6..128\}$ | $N=6$ | $\le 0.3962$ (4 plaquettes split $\Gamma$) |

As derived in [`dirac-peak-mesh-bound.md`](notes/dirac-peak-mesh-bound.md), the linearized $\Gamma$-cone carries total continuum flux $-\pi \operatorname{sgn}(\delta)$ inside a core radius $k_{\text{peak}} \sim |\delta|/v_F$. When a half-shifted mesh `(0.5, 0.5)` places one plaquette centered on $\Gamma$ with $\Delta k \gg |\delta|$, its continuum flux approaches $-\pi$; finite four-corner discretization pushes the Wilson-loop phase across the $(-\pi, \pi]$ branch cut of `cmath.phase`, flipping $-\pi$ to $+\pi - \epsilon$ and cancelling the remaining $+0$ background so the quantized sum lands on $C_{\text{FHS}} = 0$.

Notice the critical operational trap: **unshifted vs half-shifted grid dependence**. On `(0.0, 0.0)`, $\Gamma$ sits on a grid vertex so four neighboring plaquettes share the spike ($\max_p |\Phi_p| \le 0.3962\pi$), masking the under-resolution unless a half-plaquette shift or $\max_p |\Phi_p|$ bound is checked. Requiring $\max_p |\Phi_p| < 0.25\,\pi$ across both `(0.0, 0.0)` and `(0.5, 0.5)` grids (plus $\Delta k / |\delta| \lesssim 1$) catches every unsafe mesh (e.g. for $m=-1.95$, only $N=128$ satisfies both $\Delta k/\delta = 0.98$ and $\max|\Phi|/\pi = 0.1269 < 0.25$ on `(0.5, 0.5)`).

### Independent check

An independent `aitp-reader` check in **claim** mode (given only the linearized Dirac Hamiltonian and the stated flux formula, without `dirac-peak-mesh-bound.md`) re-derived $\Omega_{xy}(\mathbf{k}) = -\frac{\delta}{2(k^2+\delta^2)^{3/2}}$, verified the radial integral $\Phi(R) = -\pi\bigl(1 - |\delta|/\sqrt{R^2+\delta^2}\bigr)$, and confirmed that for $R \to \infty$ the enclosed half-integer flux $-\pi$ saturates the FHS branch-cut threshold.

---

## Decisions and retained alternatives

- **Algorithm choice (2026-12-10):** Adopted gauge-invariant FHS plaquettes paired with a $\max_p |\Phi_p| < 0.25\,\pi$ + half-shift check as the clean-limit estimator, rejecting smooth-gauge patch sewing. *Reason:* zero gauge-fixing fragility, $O(1)$ per-plaquette cost, and an explicit quantitative aliasing alarm. *Retained alternative:* smooth-gauge Wilson-loop sewing along 1D $k_x$ lines (useful if Wannier-center evolution is needed later).
