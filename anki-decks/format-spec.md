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
| `Basic` | Front, Back | **3** — `Front<TAB>Back<TAB>Tags` | inside **Back**, after `<br><br>` + the marker (see below) |
| `Basic (and reversed card)` | Front, Back | **3** — `Front<TAB>Back<TAB>Tags` | inside **Back**, same convention |
| `Cloze` | Text, Back Extra | **3** — `Text<TAB>Back Extra<TAB>Tags` | in **Back Extra** (its own real field — no `Why:` label needed, but see the marker rules below) |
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

Verified against real decks in the original author's collection — this is
their established convention, not a new invention.

### The `Why:` marker carries the confidence level (mandatory)

**The marker text is not decorative. It is the only accuracy signal that reaches
the user during review.** Tags do not — the user studies by suspending decks, not
by filtering tags, so a `needs-verification` tag is invisible at the moment the
card is actually being read. The marker is in the Back field, inside the text
they are already looking at, so it cannot be missed. Choose it by where the
rationale came from:

| Marker | Use when | Paired tag |
|---|---|---|
| `<i>Why:</i>` | the rationale is stated in, or directly follows from, the user's own source material | none required |
| `<i>Why (<Author>, <year>):</i>` | the rationale rests on a specific named source **whose attribution you have confirmed** against a supplied reference list or document | none required |
| `<i>Why (not from your source — verify):</i>` | the rationale is **bridged** from general clinical/scientific knowledge rather than the user's material (ankibro rule 9) | `needs-verification` |
| `<i>Why (simplified — competing explanations exist):</i>` | the rationale compresses a longer mechanism, the literature genuinely disagrees, or the topic is listed in `known-simplifications.md` (ankibro rules 11/16) | `needs-verification` + `contested-mechanism` |
| `<i>Why (source hedges — <the source's own qualifier>):</i>` | the user's source itself qualifies the claim ("proposed," "thought to," "mechanism unclear") — rule 15 | `needs-verification` |

**The marker and the tags must agree, always.** A card tagged
`needs-verification` with a bare `<i>Why:</i>` marker is a violation — it is
precisely the failure this convention exists to prevent, because the tag will
never be seen and the card will read as fully sourced. The reverse is equally a
violation: a cautionary marker with no matching tag.

When two rows both apply, **the more cautionary marker wins** and the tags union
(e.g. bridged *and* on a `known-simplifications.md` topic → use the "simplified"
marker, carry both tags). The cautionary rows rank, least to most cautionary:
**source-hedges → not-from-your-source → simplified.** Use that ordering rather
than re-deciding per card, so ankibro and ankibro-supervisor cannot reach
different answers about which row is "stricter" on the same combination.

**`Cloze` note type:** the rationale lives in `Back Extra`, its own real field, so
no `Why:` label is needed for the sourced case. But when any cautionary row above
applies, **lead `Back Extra` with the marker's parenthetical anyway** — e.g.
`(Not from your source — verify.) …rationale text.` The confidence signal must
survive on every note type, not just the ones with a `Why:` label.

**`Styled Basic`:** the rationale lives inside `<div class="pearl">`. Put the same
marker as the first thing inside the pearl, in `<i>` tags, before the rationale
text.

### If a marker is later corroborated

**Corroboration is not the same as source-confirmation, and the two must stay
distinguishable.** The confirmed-attribution row above means *the user's own
material named this source and you checked it against a supplied reference list
or document*. A claim confirmed by ankibro's corroboration pass is weaker: the
source was found by the agent, not supplied by the user, and may be a guideline
page or reference site with no clean `<Author, year>` at all. Collapsing both
into one marker would destroy the audit trail on exactly the cards — bridged,
unfamiliar to the user — where knowing which is which matters most.

So when the corroboration pass (see ankibro's "Corroborating bridged rationale")
confirms a claim:

- Use the confirmed-attribution marker **only if** the corroborating source has a
  genuine citable author/year. Otherwise keep the marker's parenthetical
  descriptive of the actual source (e.g. a named guideline or reference work) —
  never invent an author to fit the format.
- Drop `needs-verification`, and **add `corroborated::<year-month>`** — a
  meta-tag analogous to `corrected::<year-month>`, which keeps
  agent-corroborated cards searchable and distinct from user-source-confirmed
  ones forever after.
- **That is a Front-preserving edit** — it changes only the Back field, so it
  updates cleanly on re-import rather than orphaning the original. Do not also
  reword the Front in the same pass.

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
