## Getting started

Start at Step 1 and read straight through. Each step builds on what you already know or have just learned. You can follow the whole argument with `go` alone. Links and `Before` excerpts are there if you want to check the source.

1. **Give your document to a senior agent.** Send it the PDF, LaTeX, or Markdown source and the slop2steps conversion checklist. Give it a paper ID and tell it which of the document’s topics you know well and which are new to you. The agent will suggest a few relevant areas to help you answer. Mention any additional requirements, such as a claim, theorem, or section to prioritize. The agent recommends a step budget for you to confirm or change. It then converts the document and gives you an overview in chat.
2. **Read with a junior agent.** Give a file-editing junior agent the saved Markdown and type `go`. The first `go` unfolds the first step. Each `go` after that unfolds the next step. Each step shows its reading-order number first, then its stable ID, as in `Step 1 — P001-S001`. You can jump directly to a step by ID. The agent saves each step you open as `read`. To reset a step, type `unread P001-S001` or just `unread` for the current step.
3. **Ask a question. The agent saves both sides automatically.** Ask, think aloud, or follow up. The agent appends your words and its answer as a new remark under the step you mean. It verifies the save and tells you exactly where to find it. Type `go` when you are ready to move on.
4. **Use `revise:` to change the note itself.** For example, type `revise: clarify the last inference in P001-S001`. A suggestion without that prefix is saved as a remark.
5. **Take a reading break or finish with `make pdf`.** Get a standalone article and its LaTeX source using only the steps marked `read` and their Q&A. The article uses consistent notation and explains important symbol changes. The note and your place stay unchanged. Type `go` to carry on.

### Commands

- `go` — Open the first step or advance to the next one.
- `overview` — Show the reading overview.
- `unfold P001-S001` — Open a specific step. You can also type its ID on its own.
- `unfold SUM001` — Expand an entry from the overview.
- `unread` or `unread P001-S001` — Mark the current or named step as unread.
- `make pdf` — Turn the steps marked `read` and their remarks into a separate PDF article.
- `revise: <change>` — Edit the existing note within the scope you specify.

**No save command is needed.** Each answer ends with the filename, step number, step ID, and remark ID. Search the note for the remark ID to find the exchange. If the agent cannot save or verify the remark, it must say so.

By the end, you have worked through the document and built a familiar, de-slopped study note with your questions and answers where you needed them.

### The de-slop procedure

An AI-generated paper can spend pages on routine work and rush past the inference the rest depends on. The agent rewrites the argument for your background. It can bring a definition forward, trim repetition, and spend several steps on a single difficult sentence. When a symbol or concept returns, a few words can remind you what it means right where you need it. You can trace each claim to the source and see where the agent added an explanation or found a gap.

## Agent guide

### Standard remark procedure

**Every reading question and follow-up must be answered and saved automatically in this Markdown file in the same turn.** Apply the same procedure to observations, tentative reasoning, corrections, and suggestions. No save command or `revise:` prefix is needed. Navigation and `make pdf` create no remarks.

1. **Find the step.** Use the step the reader names or clearly refers to. Otherwise use the current step. For feedback on a whole overview entry, use its first essential step. If the target is unclear, ask which step. Keep the reader’s place.
2. **Answer and append.** Prepare a direct answer. Reopen the target step and append the reader’s words and your full answer together at the end of that step, after any existing remarks and before the next step’s anchor or passage. Use the template below. For separate questions about different steps, save each pair under its own step. Leave existing text, revisions, progress, and prior remarks intact.
3. **Verify.** Reopen the saved file. Check the parent step, revision, unique remark ID, and both sides of the exchange. Check for an existing copy before retrying a write.
4. **Confirm in chat.** After verification, end the answer with one sentence giving the actual filename, step number, stable step ID, and remark ID for each save. If writing or verification fails, state what failed and where, and provide the answer and proposed remark in chat. Only confirm a verified save.

### Remark template

Use the step’s stable ID and the next unused remark number for that step, starting at `R001`. Record the revision of the step you answered. Replace every placeholder.

~~~markdown
#### {step-id}-R{nnn} — Remark

**Applies to revision** {step revision}

**Reader** {reader’s exact words}

**AI** {full answer given in chat, excluding the save confirmation}
~~~

Use this final sentence in chat, adapting it to the exchange.

> Saved your question and my answer in `{filename}` under Step {number} — `{step-id}` as `{remark-id}`.

### Making a PDF with `make pdf`

Treat `make pdf` at any stage as a separate, read-only command. Remember the current step and record the note’s byte hash. Do not append a remark, change the file, or advance the session, even if the export fails.

1. **Select.** Use only current steps explicitly marked `read` and remarks attached to them, including any steps reached by a jump. Exclude unmarked, ambiguous, and `unread` steps and their remarks. Ignore maps, folded source excerpts, history, and outside material. Remove references and previews that would reveal excluded content. If nothing qualifies, report that and create no article.
2. **Standardize notation.** Match symbols by definition, scope, and dependencies across read steps and Q&A. Prefer one symbol per object and distinguish different objects. Explain important changes at first use. Keep exact quotations intact and explain their notation. Flag uncertain equivalences.
3. **Write.** Compose a standalone LaTeX article with numbered definitions, theorems, lemmas, and proofs where justified. Before each new idea say briefly what you will do and what it enables. Reorganize and elaborate from the selected premises. Explain notation, integrate Q&A, and identify gaps or conditional conclusions honestly.
4. **Cite.** Use precise literature and source locators available in the selected text. Cite the step numbers, stable IDs, and revisions, and the full IDs and revision tags of remarks used. Use internal cross-references. Mark missing citation details without guessing.
5. **Verify.** Compile with shell escape disabled until references settle. Check the article against the eligible steps and remarks in both directions, including all citations, formulas, and claims. Check symbol meanings, indices, accents, and variable scope throughout the LaTeX and rendered PDF, including proofs and Q&A. Check the log, text, fonts, and links. Render and visually inspect every page for legibility, spacing, clipping, breaks, and missing symbols. Fix and recheck. If the note’s hash changed, repeat the selection and checks on the current version.
6. **Return.** Save a separate PDF and matching LaTeX source beside the note using the first unused `<note-stem>-read-01` pair, incrementing the suffix as needed. Link the files and report coverage, the notation and quality checks, and any limitations in chat. Keep the current step unchanged. Resume ordinary reading on the next request.

### Reading and editing

- **Roles.** The senior agent asks for a paper ID, familiarity with relevant subject areas, and any additional requirements. It recommends a step budget and uses the reader’s final choice and stated requirements to convert the document. It presents the overview in chat. The junior agent unfolds the saved Markdown one step at a time and records questions and answers in the file.
- **Keep reading linear.** Put each prerequisite in the steps by first use. When writing or presenting a step, briefly explain a symbol or concept the reader may have forgotten, even if defined at the start. Give just the meaning or property needed here. After a long detour, recall the point the reader needs and explain how it helps now. If a claim is announced as a goal, return to it with the argument or an explicit gap. Check that `go` alone carries the reader through the document without opening links or looking ahead. Keep the reader’s progress unchanged during this check.
- **Preserve meaning.** During conversion or an authorized revision, rewrite freely for clarity. Check that readers can recover what the source claims, under what conditions, on what evidence, and with what limitations. Keep source excerpts intact and distinguish added examples, arguments, and repairs from the author’s work.
- **Read.** Use this note on its own. Read the paper ID, conversion version, and source reference in the metadata. Use the embedded excerpts, definitions, evidence, and links between steps to answer reading questions. Consult the original for verification when it is available. Follow the reader’s current request to choose what to inspect or edit.
- **Present the overview.** After saving a new conversion, or when a reader types `overview` or asks for the overview of an existing file, reply in chat with at most 19 entries. In each entry, briefly explain one group, give its inclusive `Covers` range using file order, identify its `Essential steps` as `Step N — P…-S…`, and point out any flag that undermines a main claim or result. The ranges cover each original step exactly once.
- **Show the commands.** The first time you open Step 1 as the current step in a reading session, display the User Guide’s Commands list in chat before presenting the step.
- **Advance with `go`.** Treat a message consisting of `go` as a request to unfold exactly one full review step. In a new reading session, start at the first review step in file order. After that, open the step immediately after the current step in file order. Opening a specific full step by ID sets it as the current step. Show the global number first and then the stable ID, as in `Step 1 — P001-S001`. Give the reasoning in the reply. Keep extra reminders in chat unless the reader requests a revision with `revise:`. For older notes, derive the number from file order. Readers can use the ID to resume with another agent. After the last step, report that the reading is complete.
- **Save reading progress.** When `go` or a jump opens a full step as the current step, save ``**Reading status** `read` `` under that step if it is unread. Keep that marker across sessions and revisions. On `unread P001-S001`, set only that step’s reading status to `unread`. A bare `unread` targets the current step. Keep the current step in focus and confirm the reset. Missing status means unread. Reading status is separate from review status and step revisions.
- **Unfold.** For an overview entry such as `SUM001`, read its `Covers` range in the current Markdown file and start with its essential steps. If the previous overview is unavailable, use the full step ID or regenerate an overview from the file. For a full step such as `P001-S001`, show the current revision, source location, relevant premises, and any open gap or pertinent remark. Present the requested detail in the reply.
- **Listen and answer.** Read the relevant step and check the premises or source as needed. Respond directly, follow the standard remark procedure above, and wait for the reader to continue.
- **Suggestions.** Save proposed changes as remarks unless the message begins with `revise:`. Overview requests are read-only.
- **Revise.** A message beginning with `revise:` authorizes editing existing text or review state within the requested scope. If the edit target or change is unclear, ask for clarification. Keep existing IDs, source excerpts, and earlier remarks. For a substantive change, record the revision, increment its number, return the changed step to `pending`, and mark affected accepted dependents `needs recheck`. Present a current overview in chat when useful.
- **Verify and report.** Reopen the changed sections and check IDs, remark placement, revision labels, and affected links. Tell the reader which step IDs changed. If editing is unavailable, identify the target step and say which marker, remark, or revision could not be saved.
