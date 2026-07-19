# Real Anki deck paths (read before writing any `#deck:` header)

> **THIS FILE STARTS EMPTY ON PURPOSE. FILL IT IN BEFORE YOUR FIRST DECK.**
> It describes *your* Anki collection. Nobody else's list is useful to you here.

Purpose: close the deck-path near-miss failure. A `#deck:` header that is
*almost* right does not nest — Anki creates a brand-new top-level deck, and each
repeat import then appends a `+` suffix. In the original author's collection this
is exactly how six orphan wrapper decks (`Name`, `Name+`, `Name++`, …)
accumulated before anyone noticed.

**Neither ankibro nor ankibro-supervisor can see your live Anki collection**, so
no file-level check can catch this. This manifest is the substitute: it is the
recorded truth about what paths actually exist. Consult it before writing a
`#deck:` header, and update it after any successful first import of a new deck
(or after any deck rename/move in Anki).

## How to fill this in (5 minutes, once)

1. Open Anki and look at your deck list.
2. Type the deck names in below **exactly** as Anki shows them — every space,
   capital letter, digit, and punctuation mark. `::` separates nesting levels.
3. Pick one path as the home for agent-generated decks and record it under
   "Where agent-generated decks go."
4. Update the verification date line below so a future session knows how stale
   this is.

Verified against the live collection on: **(not yet verified — fill this in)**

## Top-level decks

<!-- Replace these placeholders with your real top-level deck names. -->

- `(your top-level deck)`
- `(your top-level deck)`

## Subdecks

<!-- Optional but useful. List the subdecks you actually import into. -->

- `(Parent Deck)::(Subdeck)`

## Where agent-generated decks go

<!-- Pick ONE canonical path. Agent-generated decks become flat siblings under
     it — do not nest them inside an extra wrapper deck. -->

**`(Parent Deck)::(a subdeck you create for agent output)::<Topic Name>`**

Existing members:

- _(none yet — append each deck name here after its first successful import)_

## Confusable pairs

<!-- If two of your decks have near-identical names, record them here as a pair
     so no future session "corrects" one into the other. Delete this section if
     you don't have any. -->

| Path | Location |
|---|---|
| `(example: SomeName)` | **top-level** |
| `(example: Parent::somename)` | **nested** |

## Conventions

- Agent-generated decks are **flat siblings** under their canonical parent. Do
  not nest them inside an intermediate wrapper deck.
- **Anki does not merge decks on rename.** Renaming deck A onto an existing name
  B produces `B+`, it does not combine them. To genuinely merge: in Browse,
  select all of A's cards → Change Deck → B, then delete the empty A.
- Deck names may contain single colons (e.g. `Azotemia and BUN:Creatinine
  Ratio`); only `::` separates hierarchy levels. Don't "fix" a single colon.
- If a needed path is not listed here, do not guess — ask the user to confirm the
  exact path, then add it to this file.
