# ankibro — an Anki flashcard agent system for Claude Code

Point it at a lecture, PDF, PowerPoint, or set of notes. It writes Anki cards
with a **reason on every card**, not just bare facts, and exports plain `.txt`
files you import directly into Anki. No add-ons, no Python scripting, no genanki.

Six agents, built and hardened over roughly a dozen review cycles. The rulebooks
carry their own changelogs — including the bugs that produced each rule. That
history is the actual value here; a fresh agent written from a description won't
have any of it.

**You do not need to know how any of this works to use it.** Follow the setup
below, then read [`anki-decks/START-HERE.md`](anki-decks/START-HERE.md) — that's
the only file written for a human.

---

## What you need

| | |
|---|---|
| **Claude Code** | The CLI/desktop app. If you're reading this you probably have it. |
| **Anki** | The desktop app (free). AnkiWeb/mobile alone won't do imports well. |
| **Python 3** | Only needed if you want to feed it PowerPoint/PDF/Word files. |

For the file converter (optional but recommended):

```
pip install pypdf python-pptx python-docx
```

---

## Setup (budget an hour if this is your first time with Claude Code)

The steps themselves are short. What takes the time is the surrounding stuff:
installing Python and its three packages if you don't have them, finding your
`.claude` folder, opening Anki to transcribe your real deck names, and getting
Claude Code started in the right directory. If you've used Claude Code before,
15 minutes. If you haven't, give yourself an hour and don't rush the deck-names
step — it's the one that causes silent problems later.

**The Python install is strongly recommended, not optional in practice.** Without
it you can only feed the agent text you paste in by hand. With it, you can point
it at a lecture PowerPoint or a PDF, which is the entire point for most people.

### 1. Put the agents where Claude Code looks for them

Copy the **six agent files inside `agents/`** into your personal agents folder
(leave `ankibro-changelog.md` where it is or copy it too — it's rulebook
history the agents read on request, not an agent itself, so it's harmless
either way):

| OS | Folder |
|---|---|
| Windows | `C:\Users\<your-username>\.claude\agents\` |
| macOS / Linux | `~/.claude/agents/` |

Create the folder if it doesn't exist. Copy the `.md` files themselves, not the
`agents/` folder — you want `.claude/agents/ankibro.md`, not
`.claude/agents/agents/ankibro.md`.

Then **restart Claude Code** so it picks them up.

### 2. Put `anki-decks/` in your working folder

Make a folder somewhere for your Anki work — say `Documents/anki` — and copy the
whole **`anki-decks/`** folder into it.

> **This matters.** The agents look for `anki-decks/format-spec.md` and its
> siblings by *relative path*. They only find them if you launch Claude Code from
> the folder that contains `anki-decks/`. So: `cd` into `Documents/anki` (or open
> that folder in the app) before you start. If the agent says it can't find
> `format-spec.md`, this is why.

### 3. Fill in `deck-paths.md` — don't skip this

`anki-decks/deck-paths.md` ships as a **template full of placeholders**. It has
to describe your real Anki decks.

Open Anki, look at your deck list, and type the names into that file exactly as
Anki shows them. Instructions are at the top of the file.

**Why it matters:** the agents cannot see your Anki collection. If they write a
deck name that's *almost* right, Anki doesn't warn you — it silently creates a
brand-new deck, and every re-import after that stacks up `Name+`, `Name++`,
`Name+++`. This file is the only thing standing between you and that.

### 4. Check it worked

Start Claude Code in your `anki-decks` parent folder and say:

```
Use the ankibro-manager agent to explain what it and the other ankibro agents do.
```

If it answers as the manager, you're set.

---

## Using it

Easiest path — let the manager run the whole pipeline:

```
Use ankibro-manager: turn C:\path\to\lecture.pptx into a deck on heart failure.
```

It routes to the generator, runs the auditor over the output automatically, fixes
what the auditor flags, and gives you one summary instead of four reports.

Or call the pieces directly:

| Agent | What it does |
|---|---|
| `ankibro` | Writes the cards, exports the `.txt` files |
| `ankibro-supervisor` | Read-only auditor. Checks output against a 17-item checklist. Never edits. |
| `ankibro-manager` | Orchestrates the other five. Start here. |
| `ankibro-verifier` | Runs the corroboration pass — checks flagged claims against real sources. Has its own context window and model; `ankibro` hands off to it rather than fetching anything itself. |
| `ankibro-red-team` | Reviews the *rulebooks* for gaps. Run occasionally, not per-deck. |
| `ankibro-test-runner` | Regression-tests the auditor with planted violations. Run after editing a rulebook. |

### Then do the one check

After importing into Anki, **open one card and look for the "Why."** If it's
there, everything worked. That five-second look catches the single worst failure
this system can have. Details in `anki-decks/START-HERE.md`.

---

## Two things you'll want to change

### `Styled Basic` — a custom note type you probably don't have

The rulebooks reference a custom Anki note type called `Styled Basic`, which uses
two CSS classes (`table.t` for comparison tables, `.pearl` for rationale boxes)
for nicer-looking cards.

**This was the original author's own note type. It is not in your Anki unless you
build it.** That's fine — the agents default to stock Basic / Basic-and-reversed
/ Cloze and only offer `Styled Basic` when you opt in. If you never opt in, you
never need it.

If you *do* want it, create a note type in Anki with fields `Front` and `Back`,
name it exactly `Styled Basic`, and define `.t` and `.pearl` in its Styling tab.
One warning from the original author's experience: **any color you hardcode in a
stylesheet stays that color in dark mode too** — Anki's night mode does not
override custom CSS. Add `.nightMode`-prefixed rules or you'll get unreadable
cards that don't respond to editing.

### The academic-trajectory framing

`ankibro-red-team.md` calibrates its risk ranking to "the user's stated academic
trajectory," and several rules reason about nursing-school vs. medical-school
depth. If you're in a different program, tell the agent your actual trajectory
when you invoke it, or edit those lines. It changes what the reviewer prioritizes.

---

## What this system will not do

- **It will never generate or download an image for image-occlusion cards.** It
  will tell you which diagram to mask and which structures to cover, but you
  supply the picture. This is a hard stop, not a preference — an AI-drawn anatomy
  diagram is confidently wrong in ways you would study without noticing.
- **It cannot verify that a card is medically correct.** The auditor checks
  structure, format, atomicity, and tagging. A "Pass" verdict means the file is
  well-formed, never that the medicine is right. The rulebooks make the auditor
  say this on every verdict line, on purpose.

  What it *does* do is tell you which cards to distrust, **on the card itself**.
  The "Why" line is labeled by where the reasoning came from — a bare `Why:`
  means it came from your material, while `Why (not from your source — verify):`
  means it was filled in from general knowledge and nothing checked it. Full
  table in `anki-decks/START-HERE.md`. This exists because the earlier design put
  that signal in an Anki *tag*, and tags are invisible while you're actually
  reviewing — so in practice the warning reached nobody.

  There's also a **corroboration pass that runs by default**: at the end of
  generation it looks the flagged claims up against real sources, drawn from a
  fixed allowlist in `anki-decks/trusted-sources.md` (NLM/PubMed, CDC, WHO,
  Medscape, Cleveland Clinic, specialty-society guidelines — edit it to taste).
  Claims it confirms get upgraded; claims it can't establish stay flagged; and
  **anything a source contradicts is brought to you with the source named and
  quoted, not silently rewritten.** It's on by default on purpose — an opt-in
  safety check only ever gets invoked by someone who already suspects a problem,
  which is exactly the person who doesn't need it.

  It costs tokens: it batches by claim rather than by card, so a typical deck is
  3–8 lookups, and it stops and asks before going past 8. Roughly, expect deck
  generation to cost about double what it would without the pass. Say **"skip
  corroboration"** for any deck where you don't want it — the agent will note the
  skip in its summary rather than staying quiet about it.
- **It cannot see your Anki collection.** Both agents only ever read the exported
  file. Every format bug this system has ever had became visible at the *import
  screen*, not in the files — which is why the human check is load-bearing.

---

## Where the rules came from

Each rulebook ends with a changelog. Worth skimming once, because the entries
explain rules that otherwise look arbitrary:

- A 4-column Basic export **silently destroyed the rationale on 42 real cards.**
  Stock Basic has two fields; Anki discards an unmapped column with no error.
  Survived four design reviews because everyone was reading the file, not the
  import screen.
- The two rulebooks each kept a private copy of the column counts. They drifted,
  contradicted each other, and the disagreement caused the bug above. Shared
  *facts* now live in one file; independent *judgment* stays duplicated on
  purpose.
- Re-importing a regenerated deck **adds** cards rather than updating them if any
  question wording changed — Anki matches notes by first field only. The old,
  worse card stays scheduled next to its replacement.

If you hit something new, add a changelog entry. That's how it got this far.

---

*Shared as-is. The changelogs describe one person's collection and coursework;
the rules generalize, the anecdotes are just how they were found.*
