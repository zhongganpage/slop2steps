# slop2steps

A Codex skill for reading mathematical papers at your own pace. It turns a PDF, LaTeX file, or Markdown source into a versioned review with a proof map, source-linked steps, and flagged gaps.

## Install

Clone the repository into your personal Codex skills directory. In PowerShell, replace the URL if you are installing from a fork.

```powershell
$slopSkills = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $HOME '.codex/skills' }
New-Item -ItemType Directory -Path $slopSkills -Force | Out-Null
git clone https://github.com/zhongganpage/slop2steps.git (Join-Path $slopSkills 'slop2steps')
```

This places `SKILL.md` and its supporting directories together under `slop2steps`.

## Use

1. **Convert a paper.** In Codex, invoke `$slop2steps` with a paper. The senior agent asks for a paper ID, your math background, and any additional requirements. Choose a step budget. The default output is a versioned Markdown review plus a brief overview in chat.
2. **Read the review.** Invoke `$slop2steps` on the saved file. The junior agent opens one step at a time with `go`, tracks which steps you have read, and appends questions and answers as remarks. Use `overview` or `unfold` to navigate. Start a message with `revise:` to request an edit to existing text.

Read the [user and agent guides](assets/guides.md) for the full command list and the [format reference](references/format.md) for the review structure.
