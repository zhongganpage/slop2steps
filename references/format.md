# slop2steps format v0.1

## 3. De-slop the argument

**Make reading linear.** Starting at Step 1, a reader with the stated background should learn the source’s substantive content by moving forward one step at a time. Organize the steps around what the reader needs to know next.

- Put a reading map near the top. Identify the main claims, the reasoning and evidence that support them, and the relevant source locations. For a report with empirical claims, link its conclusions to the methods and results they rely on. Prioritize what readers need to understand the central claims. Flag unsupported claims, missing citations, and conclusions that go beyond the evidence.
- For mathematical papers with proofs, make this a proof map with exact source locations for the main theorem or co-main results, the full proof across sections and appendices, and required lemmas. Show dependencies and partial coverage. Prioritize the full proof and required in-paper lemmas before secondary results. Verify the exact external results used and how they apply.
- Introduce each unfamiliar term, symbol, assumption, or method by the time it is needed. Bring a distant definition or appendix lemma forward. When returning from a long argument, briefly recall the goal, the fact just established, and how it helps.
- When using notation or a concept introduced earlier, consider what the reader may have forgotten. Give a short reminder in the step itself, especially after a gap or when similar symbols are easy to confuse. Explain just the meaning or property needed now. For example, “Here $u_B$ is the average of $u$ over the ball $B$, so $u-u_B$ measures deviation from that average.” Skip reminders when the meaning is still clear.
- You can state a theorem or claim early as a goal. Make clear what remains to prove. Establish the premises before drawing the inference, or state explicitly that it is conditional. Return to each pending claim to show how it was settled or where a gap remains.
- Choose where to spend the reader’s step budget after mapping the argument. Prioritize moves that a main claim depends on and that are easy to miss at the reader’s level, especially where the source changes assumptions, invokes a theorem without checking its hypotheses, or moves quickly from evidence to a conclusion. Use the reader’s background to keep familiar transitions brief. Preserve enough source links to follow the whole chain.
- Break the important passages into plain-language steps, one claim, inference, definition, or connection to the evidence at a time. For a consequential move, state what later result relies on it and why it follows. If a paper says “by compactness,” locate the object, check where compactness was established, and explain the specific consequence being used. Preserve the claim’s qualifiers. Label AI additions and cite each premise, calculation, verified reference, or definition at its source. Flag unresolved gaps or unverifiable references and propose repairs separately.
- Trace premises for circularity and flag any cycle. For mathematical induction, state the base case and permitted hypothesis. At each closing milestone, check the conclusion against the original hypotheses, quantifiers, and parameter ranges. Flag the exact mismatch when the argument assumes more or proves less.

## 4. Define the format

- **Document.** Use UTF-8 Markdown and `$…$` or `$$…$$` math. Record title, paper ID, conversion and format versions, budget and count, covered scope, and the source file or link. Pin the source with a version or edition when available and a SHA-256 fingerprint for local files. [CommonMark](https://spec.commonmark.org/spec) · [GitHub math syntax](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions)
- **Rewrite for understanding.** Cover the full source unless the reader requests a narrower scope. Lead with the question a passage answers, move a definition to first use, merge repeated explanations, or express a formula in an equivalent form. Explain any change of notation. Faithful paraphrases and equivalent calculations can go directly in the reading text. Show how you derived a value the source gives in another form. Label new examples, extra reasoning, and proposed repairs so readers can tell what the agent contributed.
- **Standalone reading.** Give complete statements, hypotheses, formulas, and evidence in the visible numbered steps. State the part of a cited result the argument uses and check its conditions. When a formula matters, show it where it is needed. Keep links, maps, and `Before` excerpts available for navigation and verification. A reader should be able to skip all of them.
- **Passages.** Keep each original excerpt or labeled PDF transcription with its steps, reading draft, and open issues. When reordering material or combining related passages, cite every contributing location. Use original file and line ranges or the one-based PDF page index plus a precise locator. Include a differing printed page label. For visual evidence, specify the panel, row, or region and include the values, labels, or description the argument uses in the note. Use text or a Markdown table for the essential information and flag any evidence that could not be recovered. [W3C source anchoring model](https://www.w3.org/TR/annotation-model/#selectors)
- **Steps and IDs.** Give each step a reason, source or premise reference, and `AI` or `human` origin. An edit shows its before-and-after excerpt. A flag records the issue and evidence. A proposed repair stays separate and links to its flag. Use `P001 — Passage title` for level-two headings, `Step 1 — P001-S001 — Edit — Step title` for level-three headings, and `P001-S001-R001 — Remark` for level-four headings. Number review steps from 1 in file order across all passages. Refresh display numbers if an authorized edit changes the order, and keep IDs unique and stable with matching parent prefixes and lowercase step anchors such as `<a name="p001-s001"></a>`. [GitHub Markdown anchors](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#custom-anchors)
- **Reading status.** Save ``**Reading status** `read` `` under a step when the reader opens it as the current step. A missing field means unread. Keep the marker across sessions and revisions. An explicit `unread` request sets the named or current step to `unread`. Reading status updates affect only that field.
- **Review and revisions.** Start at revision 1 and `pending`. Change existing text or review status only in response to a message beginning with `revise:`. Readers can use it to mark a step `accepted` or `needs changes`. For substantive edits, keep the ID, record the old wording and reason, increment the revision, and return to `pending`. Mark directly and indirectly affected accepted dependents `needs recheck` and link the triggering revision. Keep earlier Q&A tied to its original revision.
- **Milestones and gaps.** When a proof is present, use paired ★ Statement and ★ End of proof markers with the same result label for each covered theorem, lemma, and proven claim. Place them immediately before the statement and after the final inference. Flag omitted or unconverted proofs when the source claims a proof. At each proof ending, list blocking flag IDs, including inherited gaps. Link flags to affected results and preserve the original flag when recording a resolution.
- **Automatic remarks.** Follow the [standard remark procedure and template](../assets/guides.md#standard-remark-procedure) for every reading exchange. Append the reader’s exact words and the full answer together in the same file, under the corresponding step, before finishing the reply. Give each follow-up its own remark ID. Verify the saved exchange and end the reply with its location. Navigation and `make pdf` create no remarks. Opening a full step updates its reading marker.
- **PDF article.** On `make pdf`, follow [the separate export procedure](make-pdf.md) using only the current `read` steps and their attached remarks. Leave the Markdown and reading session unchanged.

## 5. Present the reading overview in chat

After saving, link the review and summarize the main claims or results, their supporting argument or proof, and any blocking gaps in at most 19 labeled entries (`SUM001`, etc.). Give each entry a nonempty, inclusive `Covers` range in file order. The ranges partition all original steps exactly once. Prefer milestone or section boundaries. When a range contains a consequential move the source treats briefly, put it first in the overview entry. List and, where supported, link the essential steps as `Step N — P…-S…`, including relevant flags. Use stable IDs for ranges and link targets.

## Writing and verification

When the reader leaves the output format unspecified, save one UTF-8 Markdown review as `<paper-id>-v<N>.md`. For a Markdown review, put metadata first, then the two embedded guides, the reading map or proof map, and passages in the order that best explains the argument. Use the original source version in each locator. Include the source location, current revision, review state, reading status, origin, and reason as labeled fields when they apply. An edit’s `Before` must match its current passage exactly once. Include more context if needed. Replay the edits in order and check the reading draft. For PDF, check reading order and formulas against the rendered original. Flag unreadable symbols and pause dependent edits.

For a `revise:` command, increment the step revision on a substantive change to the claim, reasoning, or evidence. Preserve the previous text, revision, and linked remarks. Mark affected accepted dependents `needs recheck`, including indirect dependents. Link them to the triggering revision. Before leaving a written change, reopen the section and verify the stable ID, fields, and remark placement. Recheck the reading order where prerequisites or their uses changed.

### Check the review before delivery

1. **Source consistency.** Check for material changes or loss of information. For each section of the pinned input, locate its substantive claims, reasoning, evidence, qualifications, and citations across the numbered steps. Then trace each claim attributed to the source back to it. Several passages can share one explanation, and one passage can span many steps. Accept new wording, order, and equivalent formulas. Check that hypotheses, quantifiers, parameter ranges, data, units, and the strength of each conclusion retain their meaning. Restore missing substance and flag unresolved discrepancies. Keep any gap in the original argument visible even when supplying a possible solution.
2. **Standalone reading.** Simulate `go` from Step 1 to the last step without changing reading status. Use only the visible steps in order, with no lookups, jumps, source excerpts, remarks, or help from chat. At each step ask whether the reader can tell what the symbols mean here, what changed, why it follows or remains open, and how it connects to the argument so far. If the reader would need a detour, move the needed material earlier, add a small step, or give a brief reminder. Repeat the check after fixing the sequence.
3. **Record the results.** In the note, record `Source consistency` and `Standalone reading` as separate check results for the named source version and scope. Identify any unresolved item and its location. Deliver a review as complete after both checks pass.

**Checking meaning.** Suppose the source says “$|a_n| \le C$ for all $n$, with $C$ independent of $n$.” For a real sequence, a faithful rewrite is “A single interval $[-C,C]$ contains every term of the sequence.” Writing “Each term has its own bound” loses the uniformity that a later proof may need.

**Checking order.** If a report gives a success rate in §1 but defines success only in Appendix B, introduce the criterion first. Then identify who was counted, give the rate, and explain what it supports. A link from the rate to the appendix alone fails the reading check.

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

★ Statement — Claim 1. The author claims that every real number $x$ satisfying $x^2>x$ must satisfy $x>1$.

To test this, subtract $x$ from both sides and factor. The hypothesis becomes $x(x-1)>0$. This lets us check which signs the two factors can have.

#### P001-S001-R001 — Remark

**Applies to revision** 1

**Reader** Can we just divide by $x$?

**AI** We don’t yet know the sign of $x$. Dividing by a negative number reverses the inequality. Factoring keeps both possibilities in view.

<a name="p001-s002"></a>

### Step 2 — P001-S002 — Flag — Check the conclusion

**Revision** 1

Both factors can be negative. At $x=-1$, the hypothesis holds because $1>-1$, but the conclusion would require $-1>1$. This counterexample disproves Claim 1.

<a name="p001-s003"></a>

### Step 3 — P001-S003 — Proposed repair — Include the negative solutions

**Revision** 1

For $x(x-1)>0$, the factors must have the same sign. Both are negative when $x<0$ and both are positive when $x>1$. The proposed conclusion is therefore $x<0$ or $x>1$. This addresses `P001-S002`.
```

This example gives the reader three distinct decisions. They can accept the algebraic rewrite, confirm the counterexample, and assess the proposed repair independently.

After saving and verifying the exchange in Step 1, the agent ends its answer in chat with this sentence.

> Saved your question and my answer in `paper-v1.md` under Step 1 — `P001-S001` as `P001-S001-R001`.

The agent’s chat overview can cover all three steps in one entry.

> **SUM001 — Factor the inequality and check the conclusion**  
> Factoring makes the sign cases explicit. The counterexample refutes the stated conclusion, and the proposed repair adds the negative solutions.  
> **Covers** `P001-S001` through `P001-S003`  
> **Essential steps** [Step 2 — P001-S002 · Counterexample](paper-v1.md#p001-s002) · [Step 3 — P001-S003 · Proposed repair](paper-v1.md#p001-s003)
