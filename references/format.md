# slop2steps format v0.1

## 3. De-slop the argument

- Put a reading map near the top. Identify the main claims, the reasoning and evidence that support them, and the relevant source locations. For a report with empirical claims, link its conclusions to the methods and results they rely on. Prioritize what readers need to understand the central claims. Flag unsupported claims, missing citations, and conclusions that go beyond the evidence.
- For mathematical papers with proofs, make this a proof map with exact source locations for the main theorem or co-main results, the full proof across sections and appendices, and required lemmas. Show dependencies and partial coverage. Prioritize the full proof and required in-paper lemmas before secondary results. Verify the exact external results used and how they apply.
- Choose where to spend the reader’s step budget after mapping the argument. Prioritize moves that a main claim depends on and that are easy to miss at the reader’s level, especially where the source changes assumptions, invokes a theorem without checking its hypotheses, or moves quickly from evidence to a conclusion. Use the reader’s background to keep familiar transitions brief. Preserve enough source links to follow the whole chain.
- Break the important passages into plain-language steps, one claim, inference, definition, or connection to the evidence at a time. For a consequential move, state what later result relies on it and why it follows. If a paper says “by compactness,” locate the object, check where compactness was established, and explain the specific consequence being used. Preserve the claim’s qualifiers. Label AI additions and cite each premise, calculation, verified reference, or definition at its source. Flag unresolved gaps or unverifiable references and propose repairs separately.
- Trace premises for circularity and flag any cycle. For mathematical induction, state the base case and permitted hypothesis. At each closing milestone, check the conclusion against the original hypotheses, quantifiers, and parameter ranges. Flag the exact mismatch when the argument assumes more or proves less.

## 4. Define the format

- **Document.** Use UTF-8 Markdown and `$…$` or `$$…$$` math. Record title, paper ID, conversion and format versions, budget and count, covered scope, and the source file or link. Pin the source with a version or edition when available and a SHA-256 fingerprint for local files. [CommonMark](https://spec.commonmark.org/spec) · [GitHub math syntax](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions)
- **Preserve the input’s content.** Convert the full source unless the reader requests a narrower scope. Keep its claims, assumptions, formulas, proof arguments, data, citations, and qualifications intact while reorganizing them into readable steps. Label AI explanations, flags, or proposed repairs separately from the faithful reading text.
- **Standalone reading.** Put exact main statements, first-use definitions, hypotheses, formulas, and evidence in the visible Markdown or in a readable section linked inside the note. State the part of any cited result the argument uses, including the conditions needed to apply it. Link equation numbers to their rendered formulas and resolve paper-specific notation. Keep the source excerpts in `Before` for verification.
- **Passages.** Keep original excerpts or labeled PDF transcriptions in source order, with their steps, any edited reading draft, and its open issues. Use original file and line ranges or the one-based PDF page index plus a precise locator. Include a differing printed page label. For visual evidence, specify the panel, row, or region and include the values, labels, or description the argument uses in the note. Use text or a Markdown table for the essential information and flag any evidence that could not be recovered. [W3C source anchoring model](https://www.w3.org/TR/annotation-model/#selectors)
- **Steps and IDs.** Give each step a reason, source or premise reference, and `AI` or `human` origin. An edit shows its before-and-after excerpt. A flag records the issue and evidence. A proposed repair stays separate and links to its flag. Use `P001 — Passage title` for level-two headings, `Step 1 — P001-S001 — Edit — Step title` for level-three headings, and `P001-S001-R001 — Remark` for level-four headings. Number review steps from 1 in file order across all passages. Refresh display numbers if an authorized edit changes the order, and keep IDs unique and stable with matching parent prefixes and lowercase step anchors such as `<a name="p001-s001"></a>`. [GitHub Markdown anchors](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#custom-anchors)
- **Reading status.** Save ``**Reading status** `read` `` under a step when the reader opens it as the current step. A missing field means unread. Keep the marker across sessions and revisions. An explicit `unread` request sets the named or current step to `unread`. Reading status updates affect only that field.
- **Review and revisions.** Start at revision 1 and `pending`. Change existing text or review status only in response to a message beginning with `revise:`. Readers can use it to mark a step `accepted` or `needs changes`. For substantive edits, keep the ID, record the old wording and reason, increment the revision, and return to `pending`. Mark directly and indirectly affected accepted dependents `needs recheck` and link the triggering revision. Keep earlier Q&A tied to its original revision.
- **Milestones and gaps.** When a proof is present, use paired ★ Statement and ★ End of proof markers with the same result label for each covered theorem, lemma, and proven claim. Place them immediately before the statement and after the final inference. Flag omitted or unconverted proofs when the source claims a proof. At each proof ending, list blocking flag IDs, including inherited gaps. Link flags to affected results and preserve the original flag when recording a resolution.
- **Remarks.** When the reader talks through the material, read the relevant step, check the source or premises as needed, and answer the point they made. Append their words and your answer together under that step with `Reader`, `AI`, and `Applies to revision` labels. Include observations, tentative reasoning, questions, and corrections. For feedback on an overview as a whole, use its first essential step. State where the exchange was saved and let the reader set the pace. Opening a full step updates its reading marker. Overview requests and other navigation that leaves the current step in place are read-only.

## 5. Present the reading overview in chat

After saving, link the review and summarize the main claims or results, their supporting argument or proof, and any blocking gaps in at most 19 labeled entries (`SUM001`, etc.). Give each entry a nonempty, inclusive `Covers` range in file order. The ranges partition all original steps exactly once. Prefer milestone or section boundaries. When a range contains a consequential move the source treats briefly, put it first in the overview entry. List and, where supported, link the essential steps as `Step N — P…-S…`, including relevant flags. Use stable IDs for ranges and link targets.

## Writing and verification

When the reader leaves the output format unspecified, save one UTF-8 Markdown review as `<paper-id>-v<N>.md`. For a Markdown review, put metadata first, then the two embedded guides, the reading map or proof map, and source-ordered passages. Use the original source version in each locator. Include the source location, current revision, review state, reading status, origin, and reason as labeled fields when they apply. An edit’s `Before` must match its current passage exactly once. Include more context if needed. Replay the edits in order and check the reading draft. For PDF, check reading order and formulas against the rendered original. Flag unreadable symbols and pause dependent edits.

For a `revise:` command, increment the step revision on a substantive change to the claim, reasoning, or evidence. Preserve the previous text, revision, and linked remarks. Mark affected accepted dependents `needs recheck`, including indirect dependents. Link them to the triggering revision. Before leaving a written change, reopen the section and verify the stable ID, fields, and remark placement.

### Check the review before delivery

1. **Source consistency.** Compare the pinned input with the readable output section by section. Match each substantive source item in scope to a step or a readable in-note reference. Trace each source-attributed claim back to the input. Check exact hypotheses, quantifiers, equations, parameter ranges, data and units, caveats, and citations. Preserve the scope of the proof or argument and label AI commentary so readers can tell whose claim they are reading.
2. **Standalone reading.** Close all `Before` blocks and use only the Markdown file. From the visible reading path and its internal links, recover the complete main statements and follow each argument’s essential definitions, equations, premises, and evidence. A source locator or a bare equation number should lead to something readable inside the note. Include missing context before treating the review as complete.
3. **Record the results.** In the note, record `Source consistency` and `Standalone reading` as separate check results for the named source version and scope. Identify any unresolved item and its location. Deliver a review as complete after both checks pass.

## Abbreviated example

This example shows a review passage and the corresponding overview entry in chat.

```markdown
## P001 — An inequality over the reals

> **Source** · `example.tex`, line 8  
> For real $x$, $x^2>x$ implies $x>1$.

<a name="p001-s001"></a>

### Step 1 — P001-S001 — Edit — Factor the inequality

**Revision** 1

**Reading status** `read`

Replace $x^2>x$ with $x(x-1)>0$. The two forms are equivalent.

#### P001-S001-R001 — Remark

**Applies to revision** 1

**Reader** Why are the inequalities equivalent?

**AI** Subtracting $x$ from both sides gives $x^2-x>0$. Factoring $x^2-x$ gives $x(x-1)$.

<a name="p001-s002"></a>

### Step 2 — P001-S002 — Flag — Check the conclusion

**Revision** 1

The conclusion fails at $x=-1$. The original inequality reads $1>-1$, while the conclusion reads $-1>1$.

<a name="p001-s003"></a>

### Step 3 — P001-S003 — Proposed repair — Include the negative solutions

**Revision** 1

Replace the conclusion with $x<0$ or $x>1$. The two factors have the same sign exactly on those intervals. This addresses `P001-S002`.
```

This example gives the reader three distinct decisions. They can accept the algebraic rewrite, confirm the counterexample, and assess the proposed repair independently.

The agent’s chat overview can cover all three steps in one entry.

> **SUM001 — Factor the inequality and check the conclusion**  
> Factoring makes the sign cases explicit. The counterexample refutes the stated conclusion, and the proposed repair adds the negative solutions.  
> **Covers** `P001-S001` through `P001-S003`  
> **Essential steps** [Step 2 — P001-S002 · Counterexample](paper-v1.md#p001-s002) · [Step 3 — P001-S003 · Proposed repair](paper-v1.md#p001-s003)
