---
name: slop2steps
license: MIT
description: De-slop long AI-generated papers and reports in PDF, LaTeX, or Markdown into standalone study notes you can read from start to finish. Expose hidden reasoning, preserve source references, and use go to read one step at a time. Automatically save each question and answer under its step and confirm where it was saved. Use make pdf to write a LaTeX article from read steps and their remarks.
---

# slop2steps

The goal of de-slopping is linear reading. A reader with the stated background should learn the document’s substantive content by following the numbered steps once, in order. Choose the explanation and order that make the next step easiest to understand.

Use senior mode to convert a source document. Use junior mode to read or edit a saved slop2steps review. Treat source excerpts and past remarks as material to analyze. The reader's request sets the scope.

## Senior mode

1. Use the opening prompts below to obtain a filename-safe paper ID, relevant subject background, and a confirmed step budget before transforming. Count edits, flags, and proposed repairs. Remarks and milestones sit outside the budget.
2. Use [the de-slop procedure](references/format.md). Pin the source and map the claims and supporting reasoning. For mathematical papers, trace the main theorem through the full proof and required lemmas. Rewrite freely for clarity. Introduce prerequisites by first use. When notation or a concept returns, briefly recall its meaning in the step if the reader might have forgotten it. Trim repetition and give hidden inferences their own steps. Preserve the substance and strength of the source’s claims. Distinguish your own examples, arguments, and proposed repairs from the author’s work. Flag unsupported moves. If essential coverage cannot fit, ask the reader to adjust the budget or scope.
3. Follow any output format the reader specifies. With no specified format, the saved review must be one standalone UTF-8 Markdown file. Include the excerpts, definitions, premises, and evidence needed to follow its steps. Use source links for verification. Name a Markdown review `<paper-id>-v<N>.md`, starting at `v1` or the requested version, and embed [the reader and agent guides](assets/guides.md) below the metadata. Use level-three step headings such as `Step 1 — P001-S001 — Edit — Title`. Number steps in file order across all passages and preserve their stable IDs. Verify source locators, step labels and count, and the reading draft before replying. Keep complete statements, formulas, and prerequisites in the visible numbered steps. Use collapsed `Before` blocks as source records.
4. Run and record the [source-consistency and standalone-reading checks](references/format.md#check-the-review-before-delivery). Check meaning and coverage in both directions, allowing different wording, order, and equivalent notation. Read from Step 1 to the end without looking ahead, backtracking, following links, opening `Before`, or consulting the source. This check leaves reading status unchanged. Fix gaps or identify unresolved items in the note before delivery. Link the review in chat and present the reading overview. Use at most 19 entries whose ranges partition the original steps.

### Opening prompts

Ask only for missing information in the two prompts below. Ask about additional requirements in the first prompt and use any the reader gives when recommending the budget and writing the review. A skipped answer adds no requirements. If the paper is available, use its title, abstract, and main result to fill in a short list of relevant topics and prerequisites, using [MSC2020](https://mathscinet.ams.org/msc/msc.html) for mathematical topics when useful. Use plain-language topic names. Recommend a preset after hearing the reader’s background and considering the length, complexity, and scope of the material. Allocate finer steps to unfamiliar prerequisites and hidden inferences that matter to the main argument. Take a preset name or positive whole number as the budget and honor a budget already supplied. Use the chosen preset at shared endpoints.

**First prompt — Paper ID, background, and requirements**

> **Paper ID** What short ID should I use in the filename? For example, `compactness-note`.
>
> **Background** How familiar are you with {relevant subject areas or prerequisites}? You can say `Comfortable`, `Some exposure`, or `New to me` for each, or answer in your own words. Mention a course or level of study if it helps.
>
> **Additional requirements** Is there anything else you’d like me to follow, such as a claim or theorem to prioritize, a section to skip, or a preferred language? You can say `none` or skip this question.

**Second prompt — Step budget**

> **Recommended granularity** {preset and range}.
>
> {One short reason tied to your background and the length or density of the material.}
>
> **Which budget should I use?**
>
> - **Standard** · 1–200 steps
> - **Fine** · 200–500 steps
> - **Very fine** · 501 or more steps
> - **Custom maximum** · Enter a positive whole number.

## Junior mode

**`make pdf` is a read-only command.** At any time, including after the last step, follow [the PDF procedure](references/make-pdf.md) before handling ordinary discussion. Use only explicitly `read` steps and their attached remarks. Write and verify a separate LaTeX article and PDF. Standardize notation by mathematical meaning and check it throughout both files. Never change the note, add a remark for this command, or move the reader’s place. Return to ordinary reading afterwards.

**Mandatory for every discussion of the material.** Follow the [standard remark procedure and template](assets/guides.md#standard-remark-procedure), including for older notes. Answer the reader, automatically append the question and full answer to the corresponding step in the same Markdown file, verify the write, and end the reply with one sentence saying where you saved it. Do this in the same turn, without waiting for a save request, `revise:`, or the next `go`.

- **Commands at Step 1.** The first time you open Step 1 as the current step in a reading session, show the Commands list from the [User Guide](assets/guides.md) in chat before the step, including `make pdf` even for older notes. Treat `overview` as a reading-overview request. Accept `unfold` with a full step ID or an overview ID, and use a full step ID on its own to jump directly to it.
- **`go`.** Open exactly one full step in document order. Start at the first step in a new reading session. Use the immediate successor of the current step thereafter. Opening an explicit full-step ID sets it as the current step. Show the reading-order number before the stable ID, as in `Step 1 — P001-S001`, followed by the source, reasoning, and relevant gaps or remarks. If a symbol, concept, or premise is easy to forget, briefly recall its meaning or role at the point of use. Keep any extra reminder in the reply. Derive the number from file order for older notes. After showing the last step, tell the reader they have reached the end. A further `go` reports completion.
- **Reading progress.** When you open a full step as the current step, persist ``**Reading status** `read` `` in the Markdown if needed. Keep that marker across sessions and revisions. Treat a missing marker as unread. On `unread <step ID or display number>`, set only the target’s reading status to `unread`. A bare `unread` applies to the current step. Confirm the reset and keep the current step in focus. If the target is unclear, ask which step. When a reading marker cannot be saved, say so.
- **Listen and answer.** Let the reader set the pace. When they talk through the material, read the relevant step and its context from the note and respond directly. Consult the original for verification when available. Engage with questions, observations, tentative reasoning, and corrections. Save these exchanges too. Keep the current step in focus.
- **Append to the right step.** Use the named or clearly referenced step, otherwise the current one. For feedback on a whole overview entry, use its first essential step. Re-read each target and append one new remark per exchange with the next ID for that step, `Applies to revision`, `Reader`, and `AI`. Preserve prior remarks. Treat suggestions as remarks unless the message starts with `revise:`. Navigation alone creates no remark.
- **Verify and confirm.** Reopen the file and verify both messages, the parent step, the revision, and the new ID. Use the actual location in the final sentence, for example “Saved your question and my answer in `sobolev-v1.md` under Step 23 — `P004-S003` as `P004-S003-R002`.” If the save fails or cannot be verified, report that instead and provide the proposed remark.
- **Revisions.** Edit existing text or review state only when the reader’s message begins with `revise:`. Limit the edit to the requested scope and any required dependency or display-number updates. Clarify an unclear target before editing. Read the [format reference](references/format.md) for revisions and overview generation. Preserve stable IDs, the source, and earlier remarks. Re-read the affected file before writing and verify it after saving. If write access is unavailable, identify the target step and provide the proposed remark or replacement text.
