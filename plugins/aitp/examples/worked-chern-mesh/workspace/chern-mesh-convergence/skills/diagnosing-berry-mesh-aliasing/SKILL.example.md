---
name: diagnosing-berry-mesh-aliasing
description: Example distilled AITP local Skill (renamed SKILL.example.md so live plugin scanners ignore it). Detect branch-cut aliasing in FHS lattice Chern numbers near a Dirac gap closing before trusting a phase boundary.
---

# Diagnosing Berry-Curvature Mesh Aliasing in Lattice Chern Numbers

> **Example artifact only:** In a real research workspace, `aitp-distill` writes this
> file as `SKILL.md` inside the topic's `skills/<method>/` directory. It is named
> `SKILL.example.md` here solely so plugin discovery does not treat an example fixture
> as a live active Skill.

## When to apply

Use whenever a discrete Fukui–Hatsugai–Suzuki (FHS) plaquette Chern number returns
an integer near a band-gap minimum, topological phase boundary, or small mass term
$\delta$. Exact integer quantization of $C_{\text{FHS}}$ does **not** prove mesh
convergence.

## Procedure

1. **Compute the plaquette peak flux diagnostic:** Record
   $\Phi_{\max} = \max_p |\Phi_p|$ alongside $C_{\text{FHS}}$.
2. **Test a half-plaquette grid shift:** Re-evaluate on a mesh shifted by
   $(0.5\,\Delta k,\, 0.5\,\Delta k)$ relative to high-symmetry gap-closing points
   (e.g. $\Gamma, X, M$). An unshifted mesh whose vertices sit directly on the
   Dirac point splits the flux across four plaquettes and can mask aliasing.
3. **Check the acceptance thresholds:** Treat the integer $C_{\text{FHS}}$ as
   mesh-converged only when **all** of the following hold across both unshifted and
   half-shifted meshes:
   - $\Phi_{\max} < 0.25\,\pi$ (well below the $\pm\pi$ `Im ln` branch cut);
   - $\Delta k \lesssim \Delta E_{\min} / v_F$ (grid spacing resolves the Dirac
     cone core radius);
   - $C_{\text{FHS}}$ agrees between unshifted and half-shifted meshes and remains
     unchanged under a $\times 2$ mesh refinement.
4. **If $\Phi_{\max} \ge 0.25\,\pi$ or shifted grids disagree:** Refine $N$ (or
   use adaptive/local refinement around the gap minimum) before classifying the phase.

## Evidence & limits

- **Demonstrated case:** 2-band QWZ Chern insulator in
  [`mesh-sweep-report.md`](../../results/mesh-sweep-report.md), where half-shifted
  grids at $m=-1.99$ ($\delta=0.01$) returned wrong integer $C_{\text{FHS}}=0$ for
  $N=6, 10, 16$ ($\Phi_{\max} = 0.58\pi\text{–}0.87\pi$) before flipping to $-1$ at
  $N=32$ ($\Phi_{\max}=0.9966\pi$).
- **Scope limit:** Assumes a periodic reciprocal-space Brillouin-zone mesh; does
  not apply directly to disordered real-space Bott-index calculations.
