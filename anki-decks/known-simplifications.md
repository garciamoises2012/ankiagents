# Known-simplification topics (mandatory `contested-mechanism` tagging)

Purpose: close the accuracy blind spot that ankibro rule 11 / rule 9 tagging
otherwise leaves open. Those tags only fire when ankibro *recognizes* it is
bridging or compressing. A mechanism ankibro believes is a settled, directly
sourced fact — but which is actually one of medicine's commonly-oversimplified
"the textbook story diverges from the accurate story" topics — gets written with
the same flat confidence as a trivially-true fact and never gets tagged.

This file is the topic-triggered backstop. **Any card whose content falls under a
topic listed here gets `needs-verification` + `contested-mechanism` automatically,
regardless of ankibro's self-assessed confidence and regardless of whether the
rationale reads as "settled."** This works the same way rule 9's atypical-topic
default-inversion does — triggered by topic area, not by a per-card "does this
feel bridged" judgment. It does not require ankibro to be *right* about the
medicine, only to recognize that the topic is one where automatic caution beats
self-assessment.

This is a **growing list**. Add an entry whenever a topic is encountered (or a
correction reveals) that "the standard simplified story" and "the more accurate
but more complicated story" diverge in a way that matters. Removing an entry
should be rare and deliberate.

## How the two agents use this file

- **ankibro** (generation): before finalizing tags, check each card's subject
  against this list. If it matches, force `needs-verification` +
  `contested-mechanism` even if the rationale looks fully settled, and add
  "(simplified — see full pathway)" to the rationale per rule 11.
- **ankibro-supervisor** (audit, checklist item 14): structural-only check —
  if a card's topic/subtopic tag or stem clearly falls under a listed entry
  and the card lacks `contested-mechanism`, flag it. This is a string/topic
  match against this list, **not** a medical-accuracy judgment (which stays
  outside the auditor's scope).

## Listed topics

- **RANK / RANKL / OPG signaling axis** — the "RANKL drives osteoclasts, OPG is
  a decoy, estrogen shifts the ratio" story is a real but compressed account of
  a multi-input regulatory network (also modulated by PTH, calcitriol,
  cytokines, Wnt). Easy to present the estrogen→RANKL:OPG hop as the whole story.
- **Osteocyte mechanosensing / sclerostin–Wnt signaling** — "loading suppresses
  sclerostin → Wnt → bone formation" flattens a still-actively-researched
  signaling network; the loading→sclerostin→Wnt→osteoblast chain is a
  simplification of a more contested mechanotransduction picture.
- **PTH action on bone (biphasic / anabolic-vs-catabolic)** — continuous vs.
  intermittent PTH exposure has opposite net effects on bone (resorptive vs.
  anabolic). The "PTH raises serum calcium by resorbing bone" one-liner omits
  the exposure-pattern dependence that makes teriparatide work.
- **Vitamin D → calcium absorption → PTH feedback loop** — the calcitriol /
  serum-calcium / PTH / secondary-hyperparathyroidism loop is a multi-node
  feedback system frequently compressed to a single linear arrow.
- **Monoamine hypothesis of depression / antidepressant mechanism of action** —
  the "depression is caused by low serotonin (or norepinephrine/dopamine), and
  antidepressants work by raising it" story is the standard simplified
  narrative, but it is widely considered incomplete: reuptake inhibition by an
  SSRI/SNRI happens within hours, while clinical benefit typically lags 4-6
  weeks, a mismatch the simple deficit-and-replenish model doesn't explain on
  its own. The field has increasingly pointed to downstream/slower changes
  (receptor adaptation, neuroplasticity, BDNF signaling) as better explaining
  why the therapeutic timeline doesn't track the (near-immediate)
  neurotransmitter-level change. Added 2026-07-18 for the Mood Disorders and
  Suicide deck (a card naming which neurotransmitters mood-disorder
  medications act on, and the antidepressant-therapeutic-lag card, were both
  matched against this entry and tagged `contested-mechanism` even though
  both were otherwise directly sourced from the lecture).
- **Light therapy mechanism for seasonal affective disorder (SAD)** — "light
  exposure resets the circadian rhythm/melatonin secretion disrupted by reduced
  sunlight" is the standard explanation given for why light therapy works, but
  a competing/complementary retinal-serotonin-pathway account is also present
  in the literature, and the field doesn't treat either as the single settled
  mechanism. Added 2026-07-18 for the Mood Disorders and Suicide deck (a card
  on light therapy's indication for SAD was matched against this entry during
  a content-quality reconciliation pass and tagged `contested-mechanism`,
  even though the fact of the indication itself is directly sourced from the
  lecture — only the bridged mechanistic "why" is contested).

- **Epitope spreading in anti-GBM disease (Goodpasture syndrome)** — the standard
  teaching narrative describes epitope spreading as an inflammation-driven process
  that unfolds *during* active disease — basement membrane injury exposing
  "cryptic" epitopes, progressively broadening the antibody response and
  explaining relapses/atypical serology. The best available primary evidence
  (Chen et al., serial serum sampling of 40 anti-GBM patients, CJASN 2013, PMID
  23085731) found no augmentation of the epitope spectrum over the course of
  active disease, and instead proposes that intramolecular epitope spreading
  occurs mainly *before* clinical onset — broader epitope reactivity correlates
  with more severe injury cross-sectionally, but does not appear to develop
  progressively once disease is clinically active. Only one directly-on-point
  study was found (no independent second source resolves the timing question),
  so treat this as contested rather than settled in either direction. Added
  2026-07-19 for the Goodpasture and Checkpoint-Inhibitor-GBM decks.

<!-- Add new entries below as they are encountered. Keep each to: topic name —
     one line on what the common simplification is and why it's risky. -->
