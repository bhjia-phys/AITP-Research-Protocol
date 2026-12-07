# Running a research team

## Start and resume

The lead can teach, discuss possible questions and perform local work on an agreed
route directly, including looking up a convention, reproducing a known limit or
diagnosing a discrepancy. If a diagnostic becomes evidence for a new or changed
consequential claim, check that claim independently before relying on it.

For an agreed investigation, choose the team from the evidence needed. For a single
decisive claim the default is two sessions: the lead does the primary work (B) and
an independent reviewer (A) tests it by another route. Add workers when they can
deliver distinct evidence in parallel or when coordinating dependent tasks needs the
lead's attention. An explicitly delegated search for a well-posed question can itself
be an investigation. Settle an unresolved objective or physical meaning of an
observable with the researcher before starting work that depends on that choice.

Start or resume members through the host. Give each the question, conventions, scope, expected
evidence and a reason to report early. On resumption, check who is already working
and which inputs are still valid. Tell the researcher which assignments actually
started, what each can establish and which result will determine the next move.
Members act within their assignment and send requests for additional branches
to the lead. Close or release members when their
work has been integrated or explicitly suspended.

If independent review is needed, reuse a [qualifying earlier check](../../aitp-verify/SKILL.md#commission-a-second-read)
or obtain one through the host. If neither is available, explain which claim still
needs review. Continue authorized local work. A solo investigation requires an
explicit exception. Its main note can show the candidate result, local checks and
outstanding independent review together, so the researcher sees precisely how far it got.

## Choose the topology from the physics

At launch, identify the claim, what needs to be established first, which tasks
can proceed independently, and which finding would change the direction. Sketch
those dependencies and owners in the current stage plan when one exists. A small
investigation can state them in the brief. Revise affected tasks when evidence changes.

The lead writes down what would settle the question, then works backward.
For each consequential task identify its owner, required inputs and the artifact
or observation that makes its result usable by the next person. For a small
calculation this can fit in one line. Use the existing stage plan for a sustained
branch. Keep the evidence dependencies distinct from the live conversation.

| Scientific situation | Assignments and dependencies | Decision |
| --- | --- | --- |
| One decisive claim | The lead derives the result. Give A the same premises for an independent limit, counterexample or alternative derivation before sharing the lead's reasoning. | Compare under the same conventions and resolve any discrepancy before relying on the claim. |
| Several plausible mechanisms | Assign a worker per viable alternative. A identifies a common observable, baseline and test that distinguishes them. | The lead keeps, narrows or drops branches according to this comparison. Indistinguishable predictions leave the alternatives open. |
| Derivation feeds a numerical test | B1 derives the equation. A checks its assumptions and a controlled limit. B2 can prepare a benchmark immediately and uses the reviewed equation for the dependent run. | A failed limit sends the affected equation back for revision and blocks predictions that use it. |
| An unfamiliar method or obstruction | B shows A the last sound step and a minimal failing example. A inspects a relevant primary source or suggests a simplification with a check. | B tries the check. The lead revises dependent work as soon as its premise changes. |

A may include distinct physics and literature reviewers. B may include theorists
and numerical workers. Add a member when it buys a distinct piece of evidence
or removes a real bottleneck. A literature assignment should answer a specific
question about an assumption, formula, regime or precedent and return a source
location and the conditions for reuse. Use the [literature procedure](literature.md).
A purely internal identity may be settled by derivation and a controlled check.

## Respond to findings while work is live

B contacts A directly where the host permits it, or the lead immediately relays
the question. A alerts the lead when a finding changes what a branch can establish.
The lead pauses the affected descendants, identifies which previous results
survive, and sends revised inputs and a restart criterion to their owners.
Independent work continues. A change of objective, interpretation of the observable,
or material assumption outside the agreement goes back to the human. A reviewer
who supplied the fix can mentor B through it. For a consequential claim that now
depends on their shared argument, commission a fresh check, with shared inputs
and a distinct route, before integrating the claim.

## Match models to decisions

| Assignment | Starting capability and reasoning effort | Evidence of fit |
| --- | --- | --- |
| Lead, physical validity, critical independent review | Strongest available scientific reasoner, high reasoning effort | Can explain what the proposed observable establishes, identify a counterexample and trace which conclusions depend on a premise. |
| Hard analytic work, novel numerical methods, judging whether a paper applies | Strong domain reasoning, high effort for uncontrolled approximations, conflicting evidence or subtle limits | Can derive a limiting case, expose conventions and test whether assumptions transfer. |
| Implementing a reviewed equation or reproducing a specified benchmark | Reliable coding or scientific model, moderate effort | Produces reproducible inputs, a baseline and a convergence or residual check for the claimed observable. |
| Metadata, deduplication, structured extraction, routine formatting | Lightweight model or deterministic tool | Output can be checked against an identifier, source passage or explicit rule. |

Escalate on a failed control, unexplained disagreement or a change of physical
regime. Give a stronger reasoner the failing evidence and ask for a discriminating
test before expanding the run. Map these recommendations to the models and
effort settings the host actually exposes. On Gemini hosts with the local Codex CLI
(such as Google Antigravity), [aitp-codex-collaboration](../../aitp-codex-collaboration/SKILL.md)
maps the two main worker tiers cleanly via optional local Codex profiles (`-p aitp-theory`
for independent derivation checks and adversarial reviews; `-p aitp-code` for bounded
implementation and benchmark scripts). When settings are inherited or unknown,
say so. Independence comes from separately obtained evidence and can be achieved
with the same model. Where capability is insufficient for a contested claim, leave
it open. Model tiers are allocation guidance, not measured accuracy guarantees.

Keep the agreed question and supported implication in the owning research note,
dependencies and consequential changes in the existing stage plan, and evidence
with the derivation, source or run. Follow the existing [handoff and writing
ownership rules](../../aitp-memory/references/handoffs.md#work-in-parallel).
