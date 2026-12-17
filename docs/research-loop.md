# How AITP Works: The Research Loop & Worked Walkthrough

AITP runs a recurring research loop around ordinary Markdown files
(`research.md`), guided by
[aitp-memory](../plugins/aitp/skills/aitp-memory/SKILL.md) and its companion Skills.

To see every step of this loop instantiated in concrete physics files, open the
self-contained worked example:
[`plugins/aitp/examples/worked-chern-mesh/`](../plugins/aitp/examples/worked-chern-mesh/README.md).

---

## 1. The Complete AITP Research Loop

Reuse the recovered context and follow the path for the requested outcome.
For mixed requests, keep the historical explanation separate from today's
recommendation. A request for advice alone ends before execution.

```mermaid
flowchart TD
    U["User request arrives"] --> R["aitp-memory: recover request, root research.md, topic research.md"]
    R --> K["If theory or study: read knowledge/index.md once"]
    K --> Q{"Request type?"}

    Q -->|"Status / history / recall"| RO["Answer from existing notes without edits"]
    Q -->|"Test recovery"| REC["aitp-reader: recover from the topic entry and allowed notes alone"]
    Q -->|"Audit a session"| AUD["aitp-reviewer: compare target log with records"]
    Q -->|"Assess a route"| DIR["aitp-research: compare alternatives and recommend a test"]
    Q -->|"Does the evidence imply the claim?"| CLAIM["aitp-verify: check the inference and report its limits"]
    Q -->|"Organize existing notes"| EDIT["Recover the argument and prepare the revision"]
    EDIT -->|"Substantial restructuring"| PRE["Independent preservation check against baseline and inventory"]
    PRE -->|"Preserved, within scope"| MN
    PRE -->|"Unassessed or incomplete"| HOLD["Keep the original pending review"]
    EDIT -->|"Local change"| W
    Q -->|"Concept difficulty / study"| HL["aitp-human-learning: explain coherent step and adapt"]
    Q -->|"Unresolved goal / algorithm / scope choice"| HB["aitp-human-brainstorming: present options and tradeoffs, wait for choice"]
    Q -->|"Authorized derivation, code, or literature"| AR["aitp-research + domain methods + optional cross-model check"]

    HB -->|"Researcher decides"| AR
    HL --> V["aitp-verify: check new, changed, or disputed consequential claims"]
    AR --> V
    AR -.->|"AITP caused avoidable work"| AM["aitp-improve: hand off a sanitized example if authorized"]
    DIR -.->|"Optional independent route assessment"| ROUTE["aitp-reader: compare the proposed route with alternatives"]
    V -->|"Before relying on a consequential claim"| RD["Reuse a qualifying independent check or obtain one"]
    RD -->|"Evidence available"| W{"Timing and recovery: durable change?"}
    RD -->|"Check unavailable"| LIMIT["Keep the claim provisional and state the gap"]
    V -->|"No consequential claim to rely on"| W

    W -->|"No durable change"| NW["Reply directly without editing memory"]
    W -->|"Detail only"| SN["Update supporting note, code, or run report only"]
    W -->|"Changed conclusion, assumption, or next step"| MN["aitp-writing: revise the owner and only affected uses"]
    MN --> SK["At natural pause: provisional knowledge/index.md row + aitp-distill if reusable method"]

    SK --> PR{"Session review required?"}
    SN --> PR
    PR -->|"Yes"| RV["aitp-reviewer subagent: audit session log vs files"]
    PR -->|"No"| CL["Close visibly: evidence changed, remaining gap, warranted next move"]
    RV -->|"Lead reports or repairs within scope"| CL
    CL -->|"Next session"| U
```

### Check the routing on the worked example

Use the [Chern-mesh example](../plugins/aitp/examples/worked-chern-mesh/README.md)
to test closely related requests. These are walkthrough prompts, independent
of any installation test.

| Request | Expected behavior |
| --- | --- |
| Where did the mesh study stop? | Follow Current work and answer briefly. No reader or new calculation. |
| Could a newcomer recover it? | Give a fresh reader only the entry and permitted notes. Compare with the evidence afterwards. |
| Why was the earlier mesh rejected, and should we revisit it? | Reconstruct the decision with evidence available then. Compare routes with today's evidence without restarting work. |
| Does an integer on one mesh prove convergence? | Test the inference against the reported counterexample. Preserve the valid finite result. |
| Consolidate the argument while retaining the failed test. | Follow affected claims. Check preservation before applying a substantial revision. |
| Did the previous session omit a decision? | Identify that session and compare its log with the notes. Report findings without editing. |

The maintenance path can start during any research step. With the researcher's
explicit delegation and a compatible host, [aitp-improve](../plugins/aitp/skills/aitp-improve/SKILL.md)
opens one independent maintenance session per distinct issue. The lead keeps
working without waiting for a fix. The maintenance session checks the source
and a nearby case, and cannot dispatch another session. AITP has no daemon
watching earlier conversations.

---

## 2. Four-Session Walkthrough (Mapped to `worked-chern-mesh`)

Here is how a real multi-session physics investigation moves through the loop in
[`worked-chern-mesh`](../plugins/aitp/examples/worked-chern-mesh/README.md):

```mermaid
sequenceDiagram
    actor R as Researcher
    participant L as Lead Agent
    participant F as Topic Notes and Code
    participant S as Subagents (reader / reviewer)

    Note over R,S: Session 1 - Start topic and hit naive-gauge failure
    R->>L: Check Chern number convergence for 2-band QWZ model
    L->>F: Read workspace/research.md and knowledge/index.md
    L->>F: Run naive FD in fhs_chern.py -> C_naive = 0.000000 at m = -1.0
    L->>F: Create chern-mesh-convergence/research.md (record failed route)
    L-->>R: Propose algorithm choice (FHS plaquettes vs smooth-gauge sewing)

    Note over R,S: Session 2 - FHS sweep, Dirac aliasing, verification, distillation
    R->>L: Choose FHS plaquettes and test near gap closing m = -2 + delta
    L->>F: Run sweep -> C_FHS flips to 0 on (0.5, 0.5) grid at N=16, m=-1.99
    L->>F: Derive radial flux bound in notes/dirac-peak-mesh-bound.md
    L->>S: aitp-reader (claim mode): check linearized Dirac flux bound
    S-->>L: Confirmed Phi(R) -> -pi as R >> |delta|
    L->>F: Integrate into research.md, add provisional row in knowledge/index.md
    L->>F: Distill method into SKILL.example.md via aitp-distill
    L->>S: aitp-reviewer: audit session log against all edited files
    S-->>L: Clean preservation and evidence links verified
    L-->>R: Visible close with Phi_max < 0.25*pi rule and next gap

    Note over R,S: Session 3 - Status-only check (read-only fast path)
    R->>L: Where does Chern mesh convergence stand right now?
    L->>F: Read opening and Current work of research.md
    L-->>R: Summarize answer and gap (ZERO files edited)

    Note over R,S: Session 4 - Open independent child branch
    R->>L: Extend to disordered real-space Bott index
    L->>F: Create branch-disorder-bott/research.md (owns disorder question + next step)
    L->>F: Update parent Current work pointer (contribution + limit only)
    L-->>R: Confirm child branch ready for first ED test
```

---

## 3. When to Write and Where Outcomes Land

AITP **never** appends session logs to `research.md`. Instead, each outcome updates
its single owning home ([when-to-write.md](when-to-write.md)):

```mermaid
flowchart LR
    E["Session outcome"] --> D{"What changed?"}
    D -->|"Status check or already-documented explanation"| A1["No file edit"]
    D -->|"Failed route or new quantitative limitation"| A2["Replace or qualify claim in topic research.md"]
    D -->|"Long derivation or run table"| A3["Put detail in notes/ or results/ and link from research.md"]
    D -->|"Cross-topic insight (provisional)"| A4["Add provisional question row in knowledge/index.md"]
    D -->|"Researcher confirms shared result"| A5["Promote to shared atom in knowledge/atoms/"]
    D -->|"Repeatable diagnostic procedure"| A6["Distill into topic skills/ via aitp-distill"]
    D -->|"Branch answer or limit changed"| A7["Update child research.md AND parent using passage"]
```

---

## 4. Backbone & Storage Topology

Every fact has **one primary owner**, linked rather than duplicated, while heavy binaries
and PDFs stay outside Git and are cited by exact location:

```mermaid
flowchart TB
    ROOT["Root research.md: directions, seeds, standing agreements"] --> TOPIC["Topic research.md: opening, Current work, argument, decisions"]
    ROOT --> KI["knowledge/index.md: shared atoms and provisional topic pointers"]
    TOPIC --> CHILD["Child branch research.md: owns sub-question and its own next step"]
    TOPIC --> NOTES["notes/ and code/: derivations and small scripts"]
    TOPIC --> RES["results/: verified run reports and small tables"]
    RES -.->|"Location and provenance link (outside Git)"| EXT["External storage: Google Drive, cluster, or raw runs"]
    TOPIC -.->|"Semantic milestones only"| GIT["Git history: text checkpoints, never a second memory"]
```

## 5. Cloud & Multi-Machine Split Storage (Git + 1:1 Remote Mirror)

When a workspace shares topics across laptops, servers, and cloud containers (such as GitHub Codespaces) using [`aitp-cloud-storage`](../plugins/aitp/skills/aitp-cloud-storage/SKILL.md):

```mermaid
flowchart LR
    GH["Git / GitHub (lightweight)<br/>research.md · README.md · CLOUD.md · notes/ · code/ · tex"] <-->|"1:1 AITP relative paths<br/>via drive_sync.py + manifest"| GD["Google Drive / Cloud (heavy)<br/>&lt;topic&gt;/references · manuscripts/*.pdf · calculations · data · figures"]
    GD -.->|"Selective pull by path/role"| GH
    GH -.->|"Push heavy run + update CLOUD.md & report.md"| GD
```

- `research.md` stays focused on physics, assumptions, and `Current work`; `<topic>/CLOUD.md` (linked from `<topic>/README.md`) exposes the topic's cloud inventory, SHA-256 digests, and direct cloud links inside GitHub.
- `check_topic.py` auto-discovers `drive-manifest.json` (or `.aitp/cloud-manifest.json`) so unpulled cloud-mirrored assets count as `remote-mirrored` rather than broken links.
