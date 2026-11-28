---
name: compare-monitored-dynamics
description: Determine which observed change comes from a physical coupling, backaction, or retaining measurement outcomes. Use for monitored quantum systems with switched controls or a bath.
---

# Compare monitored dynamics

Recover what the control variable changes in the Hamiltonian or system–bath coupling.
Identify a fluctuating observable, the preparation, the meter state, the measured
output, and any observer access to the outcome or schedule. A prescribed classical
source has no variance from which to learn. For a bath with an existing loss channel,
monitoring its output and coupling an additional position probe implement different
instruments.

If a proposed meter replaces a tunable parameter by that parameter plus the meter
momentum, differentiate the original Hamiltonian with respect to the parameter to
identify what the pointer reads in a weak short pulse. For a parameter multiplying
a square, an initially symmetric state can reveal intensity while leaving the
conditional signed mean zero. For a coherent binary control, specify its preparation
and readout basis. Reading the same basis used to control two alternative unitaries
returns the control's initial probabilities. An interference-basis readout can carry
information about the system.

Write the outcome map and sum over outcomes to get the ensemble channel. Hold that
physical channel fixed while varying access to the record. Then change the physical
coupling at fixed readout. Include feedback explicitly if the record drives the
Hamiltonian. Test one observable accessible from the record and one ensemble control.
For a bipartite system a local trace-preserving operation preserves the other
marginal. Conditional predictions can still change between outcomes.

For example a minimum-uncertainty Gaussian pointer of position variance v, coupled
by a unit-gain position pulse, raises the variance of the conjugate momentum by
1/(4v) in units with hbar=1. Readout of the pointer reduces the measured position's
conditional variance for a Gaussian input. Averaging over readouts must recover the
ensemble variance, including the variance of conditional means. Apply the instrument
history by history before averaging nonlinear trajectory quantities over a random
schedule. Distinguish an unavailable record from a detector that was disconnected.

Before interpreting a proxy calculation, identify the response and noise kernels
of the target physical system and the normalization of the actual measured mode.
If this matching is missing, report the proxy result in its own units and give a
target observable or a bound whose derivation survives the missing match. A change
in a conditioned variance alone provides neither an entanglement measure nor a
thermodynamic transition. State which ensemble, subsystem and limiting procedure an
entropy or transition claim would require. For measurement conventions see
[Jacobs and Steck](https://arxiv.org/abs/quant-ph/0611067).
