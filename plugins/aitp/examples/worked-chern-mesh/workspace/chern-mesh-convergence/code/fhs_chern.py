#!/usr/bin/env python3
"""Fukui-Hatsugai-Suzuki (FHS) vs naive finite-difference Chern number for the QWZ model.

Standard 2-band Qi-Wu-Zhang (2006) Chern insulator on a 2D square lattice:
    H(k) = d(k) . sigma
    d(k) = (sin(kx), sin(ky), m + cos(kx) + cos(ky))

Gap closings occur at:
  - Gamma = (0, 0):       m = -2  (C jumps between 0 for m < -2 and -1 for -2 < m < 0)
  - X/Y = (pi,0), (0,pi): m =  0  (C jumps between -1 for -2 < m < 0 and +1 for 0 < m < 2)
  - M = (pi, pi):         m = +2  (C jumps between +1 for 0 < m < 2 and 0 for m > 2)

Uses Python standard library only (zero external dependencies).
"""
from __future__ import annotations

import argparse
import cmath
import json
import math
from typing import Iterable, List, Sequence, Tuple


def d_vec(kx: float, ky: float, m: float) -> Tuple[float, float, float]:
    return (math.sin(kx), math.sin(ky), m + math.cos(kx) + math.cos(ky))


def lower_band_state(kx: float, ky: float, m: float) -> Tuple[complex, complex]:
    """Return normalized lower-band eigenvector |u_-(k)> of d(k).sigma.

    Uses the south-pole spinor gauge when dz <= 0 (smooth at dz = -|d|, singular seam
    as dx, dy -> 0 with dz > 0) and switches patch when dz > 0.999 * |d| only to
    prevent 0/0 division, leaving an intentional Dirac-string gauge discontinuity in
    the naive finite-difference derivative while leaving FHS link variables invariant.
    """
    dx, dy, dz = d_vec(kx, ky, m)
    norm = math.sqrt(dx * dx + dy * dy + dz * dz)
    if norm == 0.0:
        raise ValueError(f"Gap closes at (kx={kx}, ky={ky}, m={m}); eigenvector undefined.")
    nx, ny, nz = dx / norm, dy / norm, dz / norm

    # Fixed south-pole-regular gauge away from exact north pole nz = +1:
    # H |u_-> = -|d| |u_-> => (1 - nz) u0 + (nx - i ny) u1 = 0
    # Regular at nz = -1: u0 = (nx - i ny) / sqrt(2*(1 + nz)) ... wait:
    # Check: (nz + 1) (- (nx - i ny)) + (nx - i ny)(1 + nz) = 0? Let's verify directly:
    # H_hat = [[nz, nx - i ny], [nx + i ny, -nz]].
    # Trial |u_-> = [ -(nx - i ny), 1 + nz ] / sqrt(2 * (1 + nz)):
    # Row 1: nz*(-nx+i*ny) + (nx-i*ny)*(1+nz) = nx - i*ny = -(-nx+i*ny) -> wait sign is +1!
    # So trial with -1 eigenvalue: |u_-> = [ nx - i*ny, -(1 + nz) ] / sqrt(2*(1+nz)):
    # Row 1: nz*(nx-i*ny) - (nx-i*ny)*(1+nz) = -(nx-i*ny) = -1 * u0. Exact!
    # Row 2: (nx+i*ny)*(nx-i*ny) - nz*(-(1+nz)) = (1 - nz^2) + nz + nz^2 = 1 + nz = -1 * u1. Exact!
    # Regular at nz = +1; singular at nz = -1 (Dirac string).
    if nz > -0.999999999999:
        denom = math.sqrt(2.0 * (1.0 + nz))
        return ((dx / norm - 1j * dy / norm) / denom, -(1.0 + nz) / denom)
    # Near exact north/south pole fallback (nz <= -1 + 1e-12):
    denom = math.sqrt(2.0 * (1.0 - nz))
    return ((1.0 - nz) / denom, -(dx / norm + 1j * dy / norm) / denom)


def inner(u: Tuple[complex, complex], v: Tuple[complex, complex]) -> complex:
    return u[0].conjugate() * v[0] + u[1].conjugate() * v[1]


def naive_finite_diff_chern(m: float, n: int, shift: Tuple[float, float] = (0.0, 0.0)) -> float:
    """Naive non-gauge-invariant central finite difference of Berry curvature."""
    dk = 2.0 * math.pi / n
    sx, sy = shift
    total = 0.0
    for ix in range(n):
        kx = -math.pi + (ix + sx) * dk
        for iy in range(n):
            ky = -math.pi + (iy + sy) * dk
            ux_p = lower_band_state(kx + dk, ky, m)
            ux_m = lower_band_state(kx - dk, ky, m)
            uy_p = lower_band_state(kx, ky + dk, m)
            uy_m = lower_band_state(kx, ky - dk, m)
            du_kx = ((ux_p[0] - ux_m[0]) / (2.0 * dk), (ux_p[1] - ux_m[1]) / (2.0 * dk))
            du_ky = ((uy_p[0] - uy_m[0]) / (2.0 * dk), (uy_p[1] - uy_m[1]) / (2.0 * dk))
            omega = -2.0 * inner(du_kx, du_ky).imag
            total += omega * (dk * dk)
    return total / (2.0 * math.pi)


def fhs_chern(
    m: float, n: int, shift: Tuple[float, float] = (0.0, 0.0)
) -> Tuple[float, int, float]:
    """Gauge-invariant Fukui-Hatsugai-Suzuki plaquette Chern number.

    Returns (chern_float, chern_int, max_abs_plaquette_flux).
    """
    dk = 2.0 * math.pi / n
    sx, sy = shift
    grid: List[List[Tuple[complex, complex]]] = []
    for ix in range(n):
        kx = -math.pi + (ix + sx) * dk
        col: List[Tuple[complex, complex]] = []
        for iy in range(n):
            ky = -math.pi + (iy + sy) * dk
            col.append(lower_band_state(kx, ky, m))
        grid.append(col)

    flux_sum = 0.0
    max_abs_flux = 0.0
    for ix in range(n):
        ix1 = (ix + 1) % n
        for iy in range(n):
            iy1 = (iy + 1) % n
            u00 = grid[ix][iy]
            u10 = grid[ix1][iy]
            u11 = grid[ix1][iy1]
            u01 = grid[ix][iy1]
            # Plaquette Wilson loop: <u00|u10><u10|u11><u11|u01><u01|u00>
            loop = inner(u00, u10) * inner(u10, u11) * inner(u11, u01) * inner(u01, u00)
            phi = cmath.phase(loop)  # in (-pi, pi]
            flux_sum += phi
            if abs(phi) > max_abs_flux:
                max_abs_flux = abs(phi)

    chern = flux_sum / (2.0 * math.pi)
    return chern, round(chern), max_abs_flux


def run_demo_naive() -> None:
    m = -1.0
    print(f"# Demo: Naive finite difference vs FHS at m = {m} (exact C = -1)")
    print(f"{'N':>5s}  {'shift':>10s}  {'C_naive':>14s}  {'C_FHS':>10s}  {'max|Phi|/pi':>12s}")
    for n in (16, 32, 64):
        for shift in ((0.0, 0.0), (0.37, 0.23)):
            c_naive = naive_finite_diff_chern(m, n, shift)
            c_fhs, _, phi_max = fhs_chern(m, n, shift)
            print(
                f"{n:5d}  {str(shift):>10s}  {c_naive:14.6f}  {c_fhs:10.6f}  {phi_max / math.pi:12.6f}"
            )


def run_sweep(as_json: bool = False) -> None:
    cases = [
        ("deep_trivial", -2.5, 0),
        ("deep_topo_neg", -1.0, -1),
        ("deep_topo_pos", 1.0, 1),
        ("near_gap_0.05", -1.95, -1),
        ("near_gap_0.01", -1.99, -1),
    ]
    ns = (6, 10, 16, 32, 64, 128)
    shifts = ((0.0, 0.0), (0.5, 0.5))
    records = []

    for label, m, exact_c in cases:
        # Distance to nearest gap closing at m in {-2, 0, +2}
        delta = min(abs(m + 2.0), abs(m), abs(m - 2.0))
        for shift in shifts:
            for n in ns:
                dk = 2.0 * math.pi / n
                c_val, c_int, phi_max = fhs_chern(m, n, shift)
                records.append(
                    {
                        "label": label,
                        "m": m,
                        "exact_C": exact_c,
                        "shift": list(shift),
                        "N": n,
                        "dk": dk,
                        "dk_over_delta": dk / delta,
                        "C_FHS": c_val,
                        "C_int": c_int,
                        "max_phi_over_pi": phi_max / math.pi,
                        "match": (c_int == exact_c),
                    }
                )

    if as_json:
        print(json.dumps(records, indent=2))
        return

    print(
        f"{'case':15s}  {'m':>6s}  {'exact':>5s}  {'shift':>9s}  {'N':>4s}  "
        f"{'dk':>7s}  {'dk/delta':>8s}  {'C_FHS':>8s}  {'max|Phi|/pi':>11s}  {'ok':>3s}"
    )
    for r in records:
        ok = "YES" if r["match"] else "NO"
        print(
            f"{r['label']:15s}  {r['m']:6.2f}  {r['exact_C']:5d}  {str(tuple(r['shift'])):>9s}  "
            f"{r['N']:4d}  {r['dk']:7.4f}  {r['dk_over_delta']:8.2f}  "
            f"{r['C_FHS']:8.4f}  {r['max_phi_over_pi']:11.4f}  {ok:>3s}"
        )


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="QWZ Chern number mesh benchmark (FHS vs naive).")
    parser.add_argument("--demo-naive", action="store_true", help="Compare naive FD vs FHS at m=-1.")
    parser.add_argument("--sweep", action="store_true", help="Run (m, N, shift) FHS sweep.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output for --sweep.")
    args = parser.parse_args(argv)

    if not args.demo_naive and not args.sweep:
        args.demo_naive = True
        args.sweep = True

    if args.demo_naive:
        run_demo_naive()
    if args.sweep:
        if args.demo_naive:
            print()
        run_sweep(as_json=args.json)


if __name__ == "__main__":
    main()
