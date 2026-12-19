# slop2steps

<a href="#install">
  <picture>
    <source media="(max-width: 700px)" srcset="assets/slop2steps-mobile.svg">
    <img src="assets/slop2steps.svg" width="100%" alt="Install slop2steps. A dense PDF becomes Step 23, the Sobolev Embedding Theorem. The agent automatically saves the question and answer under Step 23.">
  </picture>
</a>

[Interactive demo](https://zhongganpage.github.io/#home) · [Install the skill](#install)

A Codex skill for reading long AI-generated papers and reports across subjects. Give it a PDF, LaTeX file, or Markdown source to get a versioned review with short, source-linked steps and flagged gaps.

An AI-generated PDF (often called *AI slop*) can be overwhelming for a human reader. This problem long predates the age of AI for long math papers. AI slop makes it worse because even when correctness can be machine-checked, the exposition may be poorly aligned with human understanding.

**The core strategy of de-slopping is linear reading. We buy focus by allowing more reading steps, making it easier to understand the document at every scale, from the broadest ideas to the finest details.** The original contexts are decomposed into several easy steps. Start at Step 1 and keep typing `go`. By the last step, you should understand what the document says, how its argument works, and where gaps remain. You can ask questions at any point, and the skill automatically appends each question and answer as a remark under the corresponding step.




## 1. Turn a document into a slop2steps file

1. **Give the document to a senior agent.** Attach the PDF, LaTeX, or Markdown source in Codex and say `$slop2steps Convert this document.`
2. **Answer the opening questions.** Choose a short paper ID such as `climate-policy`. Tell the agent what you know and what you’re learning. For example, “I know climate policy. I’m new to the methods used in this report.” You can also name a claim or theorem to prioritize, a section to skip, or a preferred language.
3. **Choose a step budget.** The agent recommends a level based on your background and the document’s scope and complexity. Choose **Standard** (1–200 steps), **Fine** (200–500), **Very fine** (501+), or give a custom maximum.
4. **Get the review.** The agent saves a versioned Markdown file by default, such as `climate-policy-v1.md`, and gives you a brief overview in chat. For general documents, it maps the main claims to supporting evidence and flags missing support. For mathematical papers, it maps the proof and its dependencies.

The agent rewrites the document for you. It can bring a definition forward from an appendix, combine repeated explanations, or turn a dense sentence into several steps. When a symbol reappears many steps later, the agent can remind you what it means in a few words, such as “$u_B$, the average of $u$ over the ball $B$.” It labels its own examples and proposed repairs.

Before delivery, the agent checks that the rewrite preserves the source’s meaning and covers its substantive content. It then reads the numbered steps in order, with links and source excerpts closed, to check that each step gives you what you need to continue.

## 2. Read the saved file

1. **Open it with a file-editing agent.** Invoke `$slop2steps` on the saved Markdown or ask the agent to follow the embedded Agent Guide. In this session, the agent takes the junior reading role.
2. **Type `go`.** The agent shows the command list before Step 1. Each `go` opens one step and saves it as `read`.
3. **Ask a question. The agent saves both sides automatically.** Each question and answer becomes a new remark under the corresponding step in the same Markdown file. This includes follow-ups, observations, and corrections. You can refer to an earlier step without losing your place.
4. **Continue at your pace.** Type `go` when you’re ready. If you return in a new chat, open the same file and jump to the step ID where you want to resume.

### Make an article from what you’ve read

Type `make pdf` during a reading session or after the last step. The agent writes a standalone PDF article and supplies its LaTeX source. It builds the argument with definitions, theorems, lemmas, and proofs, explains why each new idea matters, and cites the steps, Q&A, and literature it uses. It checks the result against your reading and inspects every page.

The agent checks notation across the article, including the proofs and your Q&A. If two steps use $m$ and $\bar{x}$ for the same sample mean, it can use $\bar{x}$ throughout and explain the change. If the meanings are uncertain, it keeps them separate and flags the ambiguity.

**Only steps marked `read` and their remarks qualify.** If you read Steps 1, 2, and 8, the article draws on those three steps alone. If a proof is incomplete, the article explains what remains open. Marking a step `unread` excludes it and its remarks from future exports.

Each export gets a fresh pair of files, such as `sobolev-v1-read-01.pdf` and `sobolev-v1-read-01.tex`. Your Markdown and reading position stay unchanged. Type `go` to continue. The [PDF procedure](references/make-pdf.md) requires a LaTeX compiler and a way to render the pages for inspection.

### How to find a saved answer

**No save command is needed.** For example, if you ask about the subsequence in Step 23 of the demo, the agent appends a remark like this under that step.

```markdown
#### P004-S003-R002 — Remark

**Applies to revision** 1

**Reader** Why not the whole sequence?

**AI** Consider the constant functions 0 and 1 in alternating order. The sequence is bounded in $H^1$, but its even and odd terms have different limits in $L^2$. Each of those subsequences converges.
```

The agent reopens the file to verify the remark, then ends its answer with one sentence.

> Saved your question and my answer in `sobolev-v1.md` under Step 23 — `P004-S003` as `P004-S003-R002`.

Search the file for `P004-S003-R002` to find that exchange. If the agent cannot write or verify the remark, it must tell you and show the proposed remark in chat. The [standard procedure and Markdown template](assets/guides.md#standard-remark-procedure) travel with each new note.

## 3. Commands and reading tips

| Command | What it does |
|---|---|
| `go` | Open the first step or advance to the next one. |
| `overview` | Show the reading overview. |
| `unfold P001-S001` | Open a specific step. Typing its ID on its own also works. |
| `unfold SUM001` | Expand an entry in the overview. |
| `unread` or `unread P001-S001` | Reset the current or named step’s reading marker. |
| `make pdf` | Write a PDF article from read steps and their Q&A without changing your place. |
| `revise: <change>` | Edit existing content within the scope you specify. |

- Use source links to inspect the evidence for a claim and check any flags that affect the conclusion. In mathematical papers, look for ★ at theorem, lemma, and claim statements and at proof endings.
- A line like “by compactness” can carry the proof. The review identifies which set is compact, where that was established, and what compactness gives you at that step.
- Use the `P…-S…` ID when referring to a step across sessions. The number in `Step 12 — P003-S002` shows its current position in the file.
- Start an edit request with `revise:`, for example `revise: clarify the last inference in P001-S001`. Ordinary suggestions are saved as remarks, so you can discuss a possible correction while keeping the original step in view.

See the [user and agent guides](assets/guides.md) and the [format reference](references/format.md) for details.

## Install

Clone the repository into your personal Codex skills directory. In PowerShell, replace the URL if you are installing from a fork.

```powershell
$slopSkills = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $HOME '.codex/skills' }
New-Item -ItemType Directory -Path $slopSkills -Force | Out-Null
git clone https://github.com/zhongganpage/slop2steps.git (Join-Path $slopSkills 'slop2steps')
```

This places `SKILL.md` and its supporting directories together under `slop2steps`.

## License

slop2steps is available under the [MIT License](LICENSE).
