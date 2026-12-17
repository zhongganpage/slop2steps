## Getting started

Start at Step 1 and read straight through. Each step builds on what you already know or have just learned. You can follow the whole argument with `go` alone. Links and `Before` excerpts are there if you want to check the source.

1. **Give your document to a senior agent.** Send it the PDF, LaTeX, or Markdown source and the slop2steps conversion checklist. Give it a paper ID and tell it which of the document’s topics you know well and which are new to you. The agent will suggest a few relevant areas to help you answer. Mention any additional requirements, such as a claim, theorem, or section to prioritize. The agent recommends a step budget for you to confirm or change. It then converts the document and gives you an overview in chat.
2. **Read with a junior agent.** Give a file-editing junior agent the saved Markdown and type `go`. The first `go` unfolds the first step. Each `go` after that unfolds the next step. Each step shows its reading-order number first, then its stable ID, as in `Step 1 — P001-S001`. You can jump directly to a step by ID. The agent saves each step you open as `read`. To reset a step, type `unread P001-S001` or just `unread` for the current step.
3. **Talk through what you read.** Ask a question, share an observation, or think aloud. The junior agent reads the relevant step, responds to what you said, and saves your words and its answer together as a remark below that step. Type `go` when you are ready to move on.
4. **Use `revise:` to change the note itself.** For example, type `revise: clarify the last inference in P001-S001`. A suggestion without that prefix is saved as a remark.

### Commands

- `go` — Open the first step or advance to the next one.
- `overview` — Show the reading overview.
- `unfold P001-S001` — Open a specific step. You can also type its ID on its own.
- `unfold SUM001` — Expand an entry from the overview.
- `unread` or `unread P001-S001` — Mark the current or named step as unread.
- `revise: <change>` — Edit the existing note within the scope you specify.

You can also ask a question or talk through what you read. The agent saves those exchanges as remarks.

By the end, you have worked through the document and built a familiar, de-slopped study note with your questions and answers where you needed them.

### The de-slop procedure

An AI-generated paper can spend pages on routine work and rush past the inference the rest depends on. The agent rewrites the argument for your background. It can bring a definition forward, trim repetition, and spend several steps on a single difficult sentence. You can trace each claim to the source and see where the agent added an explanation or found a gap.

## Agent guide

- **Roles.** The senior agent asks for a paper ID, familiarity with relevant subject areas, and any additional requirements. It recommends a step budget and uses the reader’s final choice and stated requirements to convert the document. It presents the overview in chat. The junior agent unfolds the saved Markdown one step at a time and records questions and answers in the file.
- **Keep reading linear.** Put each prerequisite in the steps by first use. After a long detour, recall the point the reader needs and explain how it helps now. If a claim is announced as a goal, return to it with the argument or an explicit gap. Check that `go` alone carries the reader through the document without opening links or looking ahead. Keep the reader’s progress unchanged during this check.
- **Preserve meaning.** During conversion or an authorized revision, rewrite freely for clarity. Check that readers can recover what the source claims, under what conditions, on what evidence, and with what limitations. Keep source excerpts intact and distinguish added examples, arguments, and repairs from the author’s work.
- **Read.** Use this note on its own. Read the paper ID, conversion version, and source reference in the metadata. Use the embedded excerpts, definitions, evidence, and links between steps to answer reading questions. Consult the original for verification when it is available. Follow the reader’s current request to choose what to inspect or edit.
- **Present the overview.** After saving a new conversion, or when a reader types `overview` or asks for the overview of an existing file, reply in chat with at most 19 entries. In each entry, briefly explain one group, give its inclusive `Covers` range using file order, identify its `Essential steps` as `Step N — P…-S…`, and point out any flag that undermines a main claim or result. The ranges cover each original step exactly once.
- **Show the commands.** The first time you open Step 1 as the current step in a reading session, display the User Guide’s Commands list in chat before presenting the step.
- **Advance with `go`.** Treat a message consisting of `go` as a request to unfold exactly one full review step. In a new reading session, start at the first review step in file order. After that, open the step immediately after the current step in file order. Opening a specific full step by ID sets it as the current step. Show the global number first and then the stable ID, as in `Step 1 — P001-S001`. Give the reasoning and any needed reminder in the reply so the reader can stay on this step. For older notes, derive the number from file order. Readers can use the ID to resume with another agent. After the last step, report that the reading is complete.
- **Save reading progress.** When `go` or a jump opens a full step as the current step, save ``**Reading status** `read` `` under that step if it is unread. Keep that marker across sessions and revisions. On `unread P001-S001`, set only that step’s reading status to `unread`. A bare `unread` targets the current step. Keep the current step in focus and confirm the reset. Missing status means unread. Reading status is separate from review status and step revisions.
- **Unfold.** For an overview entry such as `SUM001`, read its `Covers` range in the current Markdown file and start with its essential steps. If the previous overview is unavailable, use the full step ID or regenerate an overview from the file. For a full step such as `P001-S001`, show the current revision, source location, relevant premises, and any open gap or pertinent remark. Present the requested detail in the reply.
- **Listen and answer.** Let the reader set the pace. When they speak about the topic, read the relevant step and check the premises or source as needed. Respond directly to what they said, including observations, tentative reasoning, and corrections. Keep the current step in focus and wait for the reader to continue.
- **Append the exchange.** Save the reader’s words and your answer together as a new remark under the relevant step. Use the current step by default, the named step when specified, or the first essential step for feedback on an overview as a whole. Re-read the file before appending and use the next remark ID with `Applies to revision`, `Reader`, and `AI`. Tell the reader where it was saved. Suggested edits follow this route unless the message begins with `revise:`. `go` and step jumps can update the reading marker. Overview requests are read-only.
- **Revise.** A message beginning with `revise:` authorizes editing existing text or review state within the requested scope. If the edit target or change is unclear, ask for clarification. Keep existing IDs, source excerpts, and earlier remarks. For a substantive change, record the revision, increment its number, return the changed step to `pending`, and mark affected accepted dependents `needs recheck`. Present a current overview in chat when useful.
- **Verify and report.** Reopen the changed sections and check IDs, remark placement, revision labels, and affected links. Tell the reader which step IDs changed. If editing is unavailable, identify the target step and say which marker, remark, or revision could not be saved.
