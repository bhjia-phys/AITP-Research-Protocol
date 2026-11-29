---
name: aitp-gemini-collaboration
description: Consult Google Gemini through Computer Use in the user's real browser for research checks or to recast a difficult GPT explanation. Use the strongest available reasoning model at its highest available thinking level for every consultation. Attach authorized material as needed.
---

# Work with Gemini in the browser

Use this during the current task whenever a Gemini exchange could change a research
decision or help the researcher understand a specific step. Explicit requests such as
“问 Gemini 这一步对不对” and “我没听懂，让 Gemini 理解后重新讲” are enough to
select the Skill. Use the researcher's standing preference when it applies. For an
ordinary step that can be settled directly or an explanation that is already clear,
continue without adding a Gemini round. In research, reuse the context recovered by
[aitp-memory](../aitp-memory/SKILL.md#the-research-cycle).

Choose the use before opening the chat:

- **Check a research step.** Recover the question, conventions, exact inference and
  evidence that would change the next action. Start a clean chat for an independent
  attempt and give Gemini the premises and check target. Ask it to derive the result
  or find a minimal counterexample before showing GPT's derivation or expected answer.
  For an adversarial review of an existing derivation, give the relevant derivation and
  ask for the first unsupported inference, its missing assumption and a check that
  would discriminate. State which context Gemini saw when reporting independence.
- **Re-explain GPT.** Recover the actual passage, the point of confusion, the
  researcher's prerequisites and the desired language. Give Gemini the relevant
  passage or faithful excerpt, with necessary definitions. Ask it first to state the
  logical chain in its own words, then rebuild the hard step in the researcher's
  language with a concrete example or one intermediate equation. Preserve notation,
  assumptions and the strength of the claim. Have Gemini label any suspected error
  separately so a change in meaning can be checked. Use
  [aitp-human-learning](../aitp-human-learning/SKILL.md) to deliver the explanation.

Use maximum reasoning for every Gemini message, including a brief clarification
or follow-up. Follow [the browser workflow](references/browser.md) to select and
verify both settings, operate the tab, attach files and read the reply. Select the
Skill automatically when useful. The particular transfer still follows the host's
authorization rules for the destination and material. Use the minimum permitted
context. Discussion of a topic with Gemini covers the requested scientific exchange,
while approval for specific unpublished passages, files or other sensitive content
depends on the actual request and host rules. A public analogue can answer a narrower
question when the project-specific material cannot be sent. Identify the limits of
that analogue and keep the project-specific check local.

Bring the answer back to the task. Use [aitp-verify](../aitp-verify/SKILL.md) to check
consequential suggestions against the actual equations, primary sources or output.
Distinguish what Gemini proposed from what the check established. If it exposed a
specific disagreement, follow up with the decisive case or missing premise. One
round can be enough. Stop when an additional exchange is unlikely to change the
answer, or when progress requires evidence or authorization that is missing.

For re-explanation, give the researcher a clear explanation directly in chat after
checking it against the original passage. Preserve a correction only where it is
supported. For research, state the checked implication and the remaining uncertainty.
Link the observed private Gemini chat URL when useful and available. If the browser
was unavailable or Gemini did not answer fully, say so and continue locally as far
as possible. Record a durable research result in its owning note when warranted by
the research cycle and the user's scope.
