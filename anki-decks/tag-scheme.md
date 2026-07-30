# Anki tag taxonomy (read before assigning tags on any new deck)

Purpose: keep tags consistent across decks made months apart, so filtering by
topic later actually works. Before tagging a new deck, check here first for an
existing top-level domain that fits. Only add a genuinely new top-level domain
when nothing here covers it — append it to this file when you do, with a short
note of what it covers.

> **This is a starter taxonomy, not a fixed one.** The domains below came from
> one nursing student's collection and are here so you don't begin from a blank
> page. Delete the ones you'll never use, rename anything that doesn't match how
> you think about your material, and add your own. What matters is that the file
> keeps growing with you — a taxonomy you actually maintain beats a "correct" one
> you ignore.
>
> **The Conventions section at the bottom is different — leave it alone.** Both
> agents' rules depend on it (meta-tag pairing, `related::` bidirectionality).
> Changing it without changing the rulebooks will desync them.

## Established top-level domains

- `renal` — kidney/dialysis pathophysiology. Subtopics seen so far: `esrd`,
  `ckd-staging`, `dialysis`, `azotemia`, `prerenal`, `intrinsic`, `postrenal`,
  `anti-gbm`, `transplant`, `nephropathy`.
- `endocrine` — hormonal/metabolic disease. `diabetes`, `myxedema-coma`,
  `thyroiditis`.
- `immunology` — immune mechanism content. `hypersensitivity`, `complement`,
  `t-cells`, `checkpoint-inhibitors`.
- `pulm` — pulmonary/respiratory. `anti-gbm`, `pneumonitis`, and a
  disease-entity example at three levels: `sarcoidosis::granuloma-mechanism`,
  `::etiology`, `::pulmonary-involvement`, `::hypercalcemia`, `::ace`,
  `::extrapulmonary`, `::diagnosis`, `::treatment`, `::nursing-management`.
- `anaphylaxis` — kept as its own top-level domain (not nested under
  `immunology`) since it spans multiple organ systems on its own. `diagnosis`,
  `assessment::skin`, `assessment::respiratory`, `assessment::cardiovascular`,
  `assessment::gi`, `differential`, `treatment`, `monitoring`,
  `patient-education`, `classification`.
- `neuro` — neurology, including the cell-biology/mechanism content underlying
  neurologic disease rather than only clinical disease entities. `parkinsons`,
  `huntingtons`, `axonal-transport` (further split into
  `axonal-transport::motor-proteins`, `::maintenance`, `::clinical`), and
  `myasthenia-gravis` (a disease-entity example, split into
  `::pathophysiology`, `::clinical-features`, `::diagnosis`, `::crisis`,
  `::treatment`).
- `oncology` — cancer care. `screening`, `staging`, `complications`,
  `epidemiology`, `research`, `biomarkers`, `prevention`, `diagnosis`.
- `pharmacology` — drug mechanism content that isn't specific to one organ
  system's domain. `neuropathy`, `cardiotoxicity`, `pharmacokinetics`. Also
  applied **cross-cutting** (alongside a disease-domain tag) to any card centered
  on an actual drug/medication class or drug interaction, regardless of which
  deck it lives in — so medication-focused cards can be searched or suspended
  across the whole collection with one tag.
- `hematology` — blood-specific content not already covered by an organ-system
  domain. `anemia`.
- `treatment` — cross-cutting treatment modalities not specific to one domain.
  `plasmapheresis`, `hormone-replacement`.
- `nursing` — nursing process/practice content that's domain-agnostic.
  `priority`, `process`, `functional-health-patterns`, `health-promotion`,
  `multidisciplinary`, `discharge-planning`.
- `psychosocial` — cross-cutting mental health/coping content not tied to a
  specific psychiatric disease entity (general coping mechanisms, client
  autonomy in communication). `depression`, `autonomy`, `pain-coping`. Kept distinct from
  `psych` below: `psychosocial` is the cross-cutting coping/communication angle,
  `psych` is the disease-entity content itself. A card can carry both.
- `psych` — psychiatric disease-entity content (diagnostic criteria, clinical
  presentation, risk assessment, treatment, nursing-process application).
  `mood-disorders`, `depression`, `depression::dsm5`, `bipolar`, `suicide`,
  `suicide::risk-factors`, `suicide::warning-signs`, `suicide::assessment`,
  `diagnostic-tools`, `treatment::pharmacologic`, `treatment::nonpharmacologic`,
  `treatment::ect`, `nursing-process::assessment`, `::analysis`, `::planning`,
  `::implementation`, `::evaluation`, `culture`.
- `nutrition` — diet-specific content. `renal-diabetic-diet`.
- `symptom` — cross-cutting symptom mechanism cards not tied to one organ system.
- `lab` — lab value interpretation. `bun-creatinine-ratio`, `classification`.
- `pathophys` — cross-cutting mechanism content (diffusion, hyperfiltration,
  thermoregulation, hormone kinetics) not specific to one domain.
- `rheum` — rheumatology / heritable connective-tissue disease *entities* (not
  just a cross-cutting mechanism). `connective-tissue`, `diagnosis`,
  `dysautonomia`, `pain-mechanism`, `history`, `care-model`, `cardiovascular`,
  `gi`, `respiratory`.
- `musculoskeletal` — bone/joint/muscle disease and physiology (disease-entity
  content, similar in spirit to `rheum`). Uses three-level tags where the disease
  itself needs its own segment before the topic split, e.g.
  `musculoskeletal::osteoporosis::risk-factors`, `::physiology`,
  `::nursing-management`, `::fracture-leverage`.
- `id` — infectious disease, another disease-entity domain (same spirit as
  `rheum`/`musculoskeletal`). `tick-borne`, `staging`, `diagnosis`,
  `chronic-symptoms`, `patient-education`, `psychosocial` (scoped under `id`
  rather than reaching for the top-level `psychosocial` domain, since it's
  specific to this disease's body-image/support-system impact).
- `sdoh` — social determinants of health: structural/upstream factors
  (socioeconomic status, access to care, the "social gradient"), health-equity
  framing, and the multi-level response they require. Kept distinct from
  `psychosocial`, which covers individual-level coping rather than the
  structural/population-level side. `equity`.
- `case` — meta-tag for case-study application cards (paired with a domain tag,
  e.g. `renal::prerenal case::application`).
- `related` — cross-deck reference meta-tag, used when a card in one deck is
  conceptually tied to a specific *other* deck's topic and it's useful to jump
  between them (e.g. `related::goodpasture-classic` on a card that contrasts with
  classic anti-GBM disease). Always paired with a real topic tag, never alone.

### A worked example of adding a domain

`psych` was added rather than extending `psychosocial` because `psychosocial`'s
existing subtopics covered cross-cutting coping/communication content, not the
depth of DSM-5 diagnostic criteria, bipolar subtype differentiation, suicide
risk-assessment tooling, and full nursing-process application that a psychiatric
lecture required. Extending it would have blurred a cross-cutting-content domain
into a disease-entity domain. **That's the test to apply when you're unsure:
is the new material cross-cutting, or is it a disease entity? Don't mix the two
under one domain.**

## Conventions

**Do not change this section without also updating `ankibro.md` and
`ankibro-supervisor.md` — their rules reference it directly.**

- Two-level `domain::subtopic` is the default depth. Only go to three levels
  (`domain::subtopic::detail`) when the subtopic genuinely has its own
  sub-structure worth filtering separately (e.g. `anaphylaxis::assessment::gi`)
  — don't do this by default.
- A card can carry more than one tag (e.g. a domain tag plus `case::application`
  or `needs-verification`), but every card needs at least one real topic tag,
  not just a meta-tag.
- `needs-verification` is a cross-cutting meta-tag (see `ankibro.md`) for
  bridged/inferred rationale content — always paired with a real topic tag,
  never used alone. Normally applied per-card by judgment. The
  **atypical-topic default-inversion** (tag every card in a deck unless it's
  confirmed lifted verbatim/directly from the source) applies when a deck's
  *topic itself* is atypical/rare/emerging/case-report-level, **or when the
  sourcing itself is fragmentary/secondhand** rather than a real primary
  document. Note that both halves of that test can change for the same deck: a
  deck first built from secondhand notes correctly carries the inversion, and a
  later rebuild from the real primary source correctly drops it.
- `contested-mechanism` is a cross-cutting meta-tag (see `ankibro.md`) for
  rationale that necessarily compresses a longer mechanism, or where genuine
  disagreement exists in the literature — a stricter subset of, and always
  paired alongside, `needs-verification` plus a real topic tag. Normally applied
  per-card by judgment, but it also fires **automatically by topic**: any card
  whose subject is listed in `known-simplifications.md` gets
  `contested-mechanism` regardless of how settled the rationale looks (ankibro
  the contested-mechanism tagging rule's topic-triggered clause; the supervisor checks this as item 14).
- `corrected::<year-month>` is a cross-cutting meta-tag for cards fixed after
  being found wrong post-hoc — always paired with a real topic tag.
- `corroborated::<year-month>` is a cross-cutting meta-tag for cards whose
  bridged rationale was later confirmed by ankibro's corroboration pass against
  a source **the agent found**, rather than one supplied by the user. Always
  paired with a real topic tag. It exists so an agent-corroborated card stays
  permanently distinguishable from one confirmed against the user's own
  reference list — both drop `needs-verification`, so without this tag the two
  would be indistinguishable afterward, and a later verification pass would have
  no way to tell which cards rest on a web source the user never saw. Added
  2026-07-19 alongside the default-on corroboration pass.
- `related::` tags are **bidirectional by convention** and must be maintained as
  such. Whenever a `related::<B>` tag is added to a card in deck A pointing at
  deck B, a reciprocal `related::<A>` tag must also be added to the matching
  card(s) in deck B — don't leave the cross-reference pointing only one way.
  When the referenced deck has no local export file (i.e. it exists only live in
  Anki, having been built by hand), the reciprocal tag cannot be added from a
  file-editing session — **flag this explicitly as outstanding manual follow-up**
  rather than silently leaving it one-directional without comment.
