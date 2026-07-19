# Export format spec — SINGLE SOURCE OF TRUTH

**Both `ankibro` and `ankibro-supervisor` must read this file before writing or
auditing any export. Neither rulebook restates these numbers.**

## Why this file exists

Until 2026-07-18, both rulebooks kept their own separate copy of the column
counts. They drifted apart and contradicted each other — one said a Basic export
had 3 columns, the other said 4; one said `Styled Basic` had 3, the other said 2.
Both agents were confidently enforcing their own version.

That divergence is not a cosmetic problem. **A column that has nowhere to go is
silently discarded by Anki at import — no error, no warning.** The 4-column Basic
mismatch destroyed the rationale on 42 real cards before anyone noticed, and the
2-column `Styled Basic` claim would have shipped every card of that note type with
no tags at all.

Two independent checkers are valuable — that's the point of having two
rulebooks, and it stays. But they must not each hold a private copy of the same
*fact*, because then the redundancy produces disagreement instead of safety.
Judgment stays duplicated; facts live here, once.

## The table

| Note type | Real fields | Export columns | Where the rationale goes |
|---|---|---|---|
| `Basic` | Front, Back | **3** — `Front<TAB>Back<TAB>Tags` | inside **Back**, after `<br><br><i>Why:</i> ` |
| `Basic (and reversed card)` | Front, Back | **3** — `Front<TAB>Back<TAB>Tags` | inside **Back**, same convention |
| `Cloze` | Text, Back Extra | **3** — `Text<TAB>Back Extra<TAB>Tags` | in **Back Extra** (its own real field — no `Why:` marker needed) |
| `Styled Basic` | Front, Back | **3** — `Front<TAB>Back<TAB>Tags` | inside **Back**, as `<div class="pearl">…</div>` |

**Tags is never a field.** It is always a trailing column, on every note type.
Dropping it ships untagged cards.

**Any other custom note type is off-limits** unless the user has confirmed its
exact field names and order in the current conversation. Anki maps columns to
fields *by position*, so a wrong guess silently misfiles content.

## The rationale convention

Stock `Basic` / `Basic (and reversed card)`:

```
…answer text.<br><br><i>Why:</i> …rationale text.
```

A source-attributed variant is also valid and preferred when the rationale rests
on a specific named source:

```
…answer text.<br><br><i>Why (Mittal et al., 2021):</i> …rationale text.
```

Verified against real decks in the original author's collection — this is
their established convention, not a new invention.

## `Styled Basic` HTML classes

Two pre-existing, night-mode-safe classes are safe to reuse. Do not author or
modify any stylesheet.

- `<table class="t">…</table>` — multi-row/column comparisons
- `<div class="pearl">…</div>` — rationale/context blocks (supports nested
  `<h3>` and `<ul><li>`)

**Never add inline color** inside these. Legacy cards that do only render
correctly because of a separate `!important` override; reproducing that pattern
re-creates a dependency on a band-aid. 79 such cards were stripped on 2026-07-18
because they were illegible in AnkiWeb.

## The check no file can do

Both agents read the exported *file*. Neither can see the Anki collection or the
import screen — which is exactly where every format failure actually appears. So
this spec cannot be self-verifying. The human check at import is not optional
belt-and-braces; it is the only step that observes the real result:

1. Column count in the preview must equal the number of entries under **Field
   mapping**. Anything unmapped is thrown away silently.
2. On a re-import, the summary should say **updated**, not **added**. All-added
   means either a deck-path near-miss (see `deck-paths.md`) or orphaned
   originals from reworded fronts.

## Related single-source files

- `tag-scheme.md` — tag taxonomy and meta-tag definitions
- `deck-paths.md` — the collection's real deck paths
- `known-simplifications.md` — topics requiring mandatory accuracy tagging
