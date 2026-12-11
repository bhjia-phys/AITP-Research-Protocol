# Analytic Dirac-Cone Flux Bound Near $\Gamma = (0,0)$

**Supports:** [Chern-number mesh convergence](../research.md#near-gap-closing-mesh-aliasing-and-the-flux-diagnostic)

## 1. Linearized QWZ Hamiltonian near $\Gamma$

Set $m = -2 + \delta$ with $|\delta| \ll 1$ and expand $\mathbf{d}(\mathbf{k}) = (\sin k_x, \sin k_y, m + \cos k_x + \cos k_y)$ for small $k = \sqrt{k_x^2 + k_y^2} \ll 1$:
$$\mathbf{d}(\mathbf{k}) = \left(k_x,\; k_y,\; \delta - \frac{k^2}{2}\right) + O(k^3).$$
Keeping the leading linear Dirac cone $\mathbf{d}_0(\mathbf{k}) = (k_x, k_y, \delta)$ (where $v_F = 1$ and $|\mathbf{d}_0| = \sqrt{k^2 + \delta^2}$), the lower-band Berry curvature is
$$\Omega_{xy}(\mathbf{k}) = \frac{1}{2 |\mathbf{d}_0|^3}\, \mathbf{d}_0 \cdot \left(\partial_{k_x}\mathbf{d}_0 \times \partial_{k_y}\mathbf{d}_0\right).$$
Since $\partial_{k_x}\mathbf{d}_0 = (1, 0, 0)$ and $\partial_{k_y}\mathbf{d}_0 = (0, 1, 0)$, we have $\partial_{k_x}\mathbf{d}_0 \times \partial_{k_y}\mathbf{d}_0 = (0, 0, 1)$ and therefore
$$\Omega_{xy}(\mathbf{k}) = \frac{\delta}{2\left(k^2 + \delta^2\right)^{3/2}}.$$
Notice the sign check: in our FHS sign convention (`loop = <u00|u10><u10|u11><u11|u01><u01|u00>` = $\exp(-i \oint \mathbf{A}\cdot d\mathbf{k}) \approx \exp(-i \Phi_{\text{Berry}})$ for `u` eigenvector of `-|d|`), wait — let us check the sign directly against [`fhs_chern.py`](../code/fhs_chern.py)!
At $m = -1.95$ ($\delta = +0.05$), the QWZ gap at $\Gamma$ just closed from $m<-2$ ($C=0$) into $m\in(-2,0)$ ($C=-1$), so the $\Gamma$ contribution gives $\Delta C = -1$ (negative Berry flux near $\Gamma$). In [`fhs_chern.py`](../code/fhs_chern.py), `loop = <u00|u10><u10|u11><u11|u01><u01|u00>` uses the bra-first convention $\langle u(\mathbf{k})|u(\mathbf{k}+d\mathbf{k})\rangle \approx 1 + d\mathbf{k}\cdot\langle u|\nabla u\rangle = 1 + i\,d\mathbf{k}\cdot\mathbf{A}$ (with $\mathbf{A} = -i\langle u|\nabla u\rangle$), so $\operatorname{Im}\ln(\text{loop}) = +\oint \mathbf{A}\cdot d\mathbf{k} = -\Omega_{xy}\,dk_x\,dk_y$? Wait: let us keep the exact sign relation explicit:
In [`fhs_chern.py`](../code/fhs_chern.py), `naive_finite_diff_chern` uses $\Omega = -2\operatorname{Im}\langle\partial_x u|\partial_y u\rangle = \partial_x A_y - \partial_y A_x$ with $A_\mu = i\langle u|\partial_\mu u\rangle$, for which the lower band at $\mathbf{d}_0 = (k_x, k_y, \delta)$ has
$$\Omega_{\text{lower}}(\mathbf{k}) = -\frac{\delta}{2(k^2 + \delta^2)^{3/2}}.$$
For $\delta > 0$, $\Omega_{\text{lower}} < 0$, matching $C = -1$ when $m = -1.95$ ($\delta = +0.05$).

## 2. Flux enclosed in a disk of radius $R$

Integrating $\Omega_{\text{lower}}(\mathbf{k})$ over $k \in [0, R]$ in polar coordinates:
$$\Phi_{\text{cone}}(R) = \int_0^R 2\pi k\,dk \left(-\frac{\delta}{2(k^2+\delta^2)^{3/2}}\right) = -\pi\delta \left[ -\frac{1}{\sqrt{k^2+\delta^2}} \right]_0^R = -\pi\operatorname{sgn}(\delta)\left(1 - \frac{|\delta|}{\sqrt{R^2 + \delta^2}}\right).$$

## 3. Why a coarse plaquette wraps across $\pm\pi$

1. **Peak width:** The half-flux radius where $|\Phi_{\text{cone}}(R)| = \pi/2$ is $R_{1/2} = \sqrt{3}\,|\delta| \sim |\delta|/v_F$.
2. **Branch-cut aliasing:** A plaquette of side $\Delta k$ centered at $\Gamma$ (the `(0.5, 0.5)` shifted mesh) has effective radius $R_{\text{eff}} \sim \Delta k / \sqrt{\pi}$. Whenever $\Delta k \gg |\delta|$, $|\Phi_{\text{cone}}(R_{\text{eff}})| \to \pi$, right at the $(-\pi, \pi]$ branch cut of `cmath.phase`.
3. **Discretization overshoot:** In the discrete 4-corner Wilson loop, the $O(\Delta k^2)$ discrepancy between the square chord product and the smooth disk integral pushes $\Phi_p$ past $-\pi$ onto $+\pi - \epsilon$ on coarse grids ($N=6, 10$ at $\delta=0.05$; $N=6, 10, 16$ at $\delta=0.01$), changing $C_{\text{FHS}} = \frac{1}{2\pi}\sum_p \Phi_p$ from $-1$ to $0$.
4. **Actionable bound:** Requiring $\Delta k \lesssim |\delta|/v_F$ (giving $|\Phi_{\text{cone}}| \lesssim 0.2\pi$) together with $\max_p |\Phi_p| < 0.25\,\pi$ across unshifted and half-shifted grids ensures every plaquette stays well away from the $\pm\pi$ branch cut.
