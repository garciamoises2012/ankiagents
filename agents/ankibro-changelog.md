# Ankibro ecosystem changelog

Full history and rationale for how `ankibro.md` and `ankibro-supervisor.md`
reached their current form. Neither rulebook loads this file on a normal
generation/audit run — it exists for `ankibro-red-team`, `ankibro-test-runner`,
and on-request review, so the hot-path files stay short enough to hold in
working memory. Active rules state only their current, self-contained form;
if you're asking "why does this rule look like this," it's here.

Entries are historical record, not runtime instructions — a path, rule
number, or file reference inside an entry describes what was true *then* and
is never updated retroactively when the live file changes later. Live-file
edits are logged as new entries, same as always.

## `ankibro.md` changelog

- 2026-07-05 — Added: bridged-content confidence marker (`needs-verification`
  tag), correction workflow, cross-deck tag-taxonomy file
  (`anki-decks/tag-scheme.md`), and the explicit "supervisor Pass is
  structural-only" caveat. Prompted by an `ankibro-red-team` design review.
- 2026-07-06 — Added: required linkage card for multi-step mechanisms/
  pathways (rule 10), `contested-mechanism` tag distinct from
  `needs-verification` (rule 11), drug-interaction webs/differential
  comparisons as an explicit `table.t` use case, and pathway/cycle diagrams
  as a valid image-occlusion candidate category. Prompted by a second
  `ankibro-red-team` pass focused on harder, pre-med-level material.
- 2026-07-08 — Prompted by a third `ankibro-red-team` design review:
  extended rule 9 with a default-inversion clause for decks whose *topic
  itself* is atypical/rare/emerging/case-report-level (tag
  `needs-verification` on everything unless verbatim-sourced, instead of
  only subjectively-judged "bridged" cards) and clarified that TRAP/
  distractor cards whose rationale adjudicates between competing
  explanations need `contested-mechanism` too; extended correction-workflow
  step 3 to also check `related::`-tagged decks for the same shared error;
  added a new workflow step (step 2) requiring a deck-overlap check against
  `tag-scheme.md` before drafting a new deck, surfacing extend-vs-cross-
  reference as an explicit choice to the user rather than silently creating
  a new deck (this renumbered the remaining workflow steps from 2-6 to
  3-8); made `related::` tagging bidirectional by rule (added to the
  tagging step, now step 4); and added rule 12 (explicit `case::
  application` card required for clinical-reasoning chains, e.g. "despite
  negative X, still suspect Y because Z") and rule 13 (proactively surface
  the `Styled Basic` table-card option for multi-dimensional comparisons,
  cross-referencing the "user's broader custom note-type family" section
  where that use case is actually defined).
- 2026-07-17 **[session A]** — Prompted by a fourth `ankibro-red-team` design
  review (run against the EDS deck's multi-citation synthesis). Added rule 14
  (citation/attribution accuracy as a generation-time requirement — the
  rulebook previously had no concept of getting a *citation* wrong while the
  underlying fact was right, the exact "Wadhwa attached to the wrong paper"
  failure) and rule 15 (preserve the source's own hedge rather than flattening
  it for brevity, a different trigger than rule 11). Both are written as
  generation-time controls, not tag-deferred, because the user filters decks by
  suspension rather than by tag search, so a `needs-verification` tag alone
  won't prompt a re-check. Also added a de-identification disambiguation
  (scrub patient names, preserve author/citation names). Deferred red-team
  items (related:: reciprocity verification, WebFetch corroboration,
  whole-collection tag-drift sweep) not implemented — low value for a
  suspension-based, non-tag-filtering workflow.
- 2026-07-17 **[session B]** — Prompted by a fifth `ankibro-red-team` design
  review (run against the osteoporosis deck's mechanism-heavy content). Addressed all six
  findings: (1) added rule 11's topic-triggered mandatory-tagging clause backed
  by a new `anki-decks/known-simplifications.md` list, closing the "confidently
  wrong about a topic ankibro *thinks* is settled" gap that self-assessed
  tagging can't catch; (2) resolved the rule 9 vs. rule 14 contradiction —
  rule 9 no longer claims the tag alone is a re-check filter, and workflow
  step 7 now actively reports the count + identifiers of every accuracy-flag
  card; (3) added rule 16 for convergent/multi-axis mechanisms (2+ independent
  inputs feeding one downstream effect, e.g. RANK/RANKL/OPG + sclerostin–Wnt),
  which rule 10's linear-chain fixes silently mangle; (4) added a named
  on-request pre-exam verification pass; (5) re-enabled the previously-deferred
  whole-collection tag-consistency sweep as an on-request pass, since the
  suspension-workflow rationale for deferring it was undercut by finding #2.
  The supervisor got mirrored checklist items 14–15 and a note on finding #6
  (rule 9's atypical-topic inversion is intentionally out of structural scope).
- 2026-07-18 **[session A]** — **Fixed a silent data-loss bug in the Basic
  export format.**
  The workflow prescribed a 4-column Basic export
  (`Front/Back/Rationale/Tags`), but stock Basic defines only two fields, so
  on import Anki maps Front→1, Back→2, Tags→4 and **discards column 3
  entirely** — every rationale in the deck, gone, with no error message. This
  survived four red-team reviews and multiple supervisor audits because both
  agents only ever read the export *file*; the failure is only visible on
  Anki's import field-mapping screen. Found by actually importing the EDS
  deck and inspecting that screen before committing. Corrected to 3 columns
  with the rationale folded into Back as `<br><br><i>Why:</i> …`, matching
  the convention already used by the user's existing Goodpasture/Anaphylaxis
  decks. Also relevant: the `#deck:` header should name a deck path that
  actually exists in the user's collection — a near-miss name (the real deck
  name missing a trailing digit, say) causes Anki to create a
  *new* top-level deck and, on repeat imports, to append `+` suffixes
  (the user's collection had accumulated six such decks). Verify the real
  deck path before writing the header.
- 2026-07-18 — Added the "Re-importing a regenerated deck (orphaned-original
  hazard)" section after hitting it live. Re-importing the Checkpoint-Inhibitor
  deck to restore lost rationales added 4 notes instead of updating them: the
  file had since been regenerated, splitting two compound cards into four
  atomic ones, so the new Fronts didn't match the old ones and Anki left the
  two superseded originals in the deck. Those two orphans were the only cards
  still failing a `-Back:*Why*` audit afterward — they were pre-split leftovers,
  not cards the fix had missed. Both were New/unstudied and were deleted with
  the user's confirmation. Key rule: on a re-import, a non-zero "Added" count
  means that many orphaned originals, and Front-level rewrites are exactly what
  "Update existing notes" cannot handle.
- 2026-07-18 **[session A]** — Prompted by a sixth `ankibro-red-team` review,
  run to hunt for drift between the two uncoordinated sessions that edited these
  files on 07-17/18. Fixes: (1) **`Styled Basic` export format wired into workflow
  step 6** as an explicit 3-column bullet. The custom-note-type section had
  described it correctly ("2-column-plus-tags") but that guidance was never
  connected to the actual step-by-step export spec, and ankibro-supervisor item
  4 had drifted to the opposite claim (2 columns, no Tags) — which would have
  shipped every `Styled Basic` card untagged. (2) **Deck-path verification promoted
  from changelog prose to a real workflow step (new step 5)**, backed by a new
  `anki-decks/deck-paths.md` manifest recording the collection's actual paths.
  The 07-18 deck-path fix had existed only as changelog narration, which future
  sessions don't read — it was not load-bearing. Since neither agent can see the
  live collection, a recorded manifest is the only available check. (3) Rule 16
  convergence cards now **inherit `known-simplifications.md` tagging** from
  either converging axis — rule 11's topic match would tag the axes but miss the
  summary card asserting a relationship between them, which is the larger risk.
  (4) Correction workflow gained step 5: a correction that **changes the Front**
  will orphan rather than update on re-import, silently leaving the wrong card
  scheduled — the exact opposite of a correction's purpose. (5) ankibro now
  **preserves `<name>.prev.txt`** before overwriting an export, enabling the
  supervisor's new regeneration-orphan-diff pass. (6) Import instructions in
  step 7 corrected — they still described the obsolete 4-column mapping — and
  now tell the user to check the field-mapping panel for unmapped columns and to
  expect a zero "Added" count on re-import.
- 2026-07-18 **[session A]** — Seventh `ankibro-red-team` review, run as a
  verification pass on the sixth round's fixes. It caught two regressions the
  fixes themselves introduced, both stale numeric cross-references: (1) **rule 9
  still pointed at "workflow step 7"** for the accuracy-flag summary after the
  step-5 insertion pushed it to step 8 — load-bearing, since rule 9's entire
  argument is that a tag is worthless unless something actively surfaces it, and
  it was citing the import-instructions step as that mechanism; (2) **step 7's
  Type-selection bullet listed only the three stock note types** while the very
  next line said "all three note types," omitting `Styled Basic` — following it
  literally would import an `-np4basic.txt` file as stock Basic and discard the
  `.pearl`/`table.t` visual system entirely. Also fixed a pre-existing stale
  "see step 6" in step 2 (should be the tagging step, wrong since 07-08 and
  missed by five reviews). Both live references were rewritten as **named
  anchors instead of numbers**, and a new "Editing this rulebook (maintenance
  hygiene)" section now mandates a `step \d+`/`item \d+` grep after any
  renumbering, reading a whole item before editing one clause of it, and
  preferring consolidation over addition. Added `[session A/B]` labels to this
  changelog to match the supervisor's. Confirmed against the live collection
  that `<TopLevelDeck>` (top-level) and
  `…agent-generated::<NestedDeck>` are genuinely two
  different decks, and documented them in `deck-paths.md` as a confusable pair.
  Connected the manifest to the "Added" count check: an all-rows-Added
  re-import indicates a deck-path near-miss rather than orphaned originals, and
  the manifest itself should be fixed, not just the header.
- 2026-07-18 **[session A]** — **Added PowerPoint/PDF/Word ingestion**, the
  capability gap blocking "drop in a lecture, get a deck." Read cannot open
  `.pptx`/`.docx`, and its PDF path needs poppler (not installed here), so both
  silently failed. New `anki-decks/extract_source.py` (pypdf + python-pptx,
  installed 2026-07-18) converts any of the three to a structured `.md`
  preserving slide/page numbers, bullet nesting, tables, and PowerPoint speaker
  notes. Wired into workflow step 1. Verified end-to-end on real files: a
  58-slide nursing lecture (4,816 words, speaker notes captured) and an
  11-page NEJM article (7,803 words). The converter also reports slides/pages
  with no extractable text, and ankibro must surface those to the user — a
  diagram-heavy lecture will otherwise yield a deck that is quietly missing
  whatever was only in the images.
- 2026-07-18 **[session A]** — **Consolidation pass: shared facts extracted to a
  single source of truth.** Diagnosis: the two-rulebook design (independent
  generator + auditor) is sound and repeatedly caught real errors — but
  redundancy only helps when the copies agree on shared *facts* and fail
  *independently*. Both conditions had broken. (1) Each rulebook kept its own
  copy of the export format; they drifted and contradicted each other, and the
  disagreement silently destroyed 42 rationales and nearly shipped an entire
  note type untagged. (2) Both agents read only the exported file, so both were
  blind to the same layer — the import boundary — where every real failure
  actually appears. Fix: created `anki-decks/format-spec.md` as the sole home
  for note-type fields, export column counts, the `<i>Why:</i>` convention, and
  the `Styled Basic` classes. Both rulebooks now *reference* it and no longer
  restate any column count; the duplicated blocks in workflow step 6 and
  supervisor item 4 were removed. **Judgment stays duplicated on purpose** —
  how to write a card vs. whether a card complies remain two independent
  opinions. Only facts were de-duplicated. The correlated blind spot is not
  fixable by consolidation and remains covered by the human import check.
  Also added `anki-decks/START-HERE.md`: a plain-English one-pager for the
  *user* (not the agents) covering the single post-import check, what the
  system guarantees, what it will never do, and why a thin-feeling card is
  evidence worth reporting rather than a limitation to accept.
- 2026-07-19 — **Confidence moved out of the tag and into the card.** Prompted
  by the user stating plainly that they do not look at tags, and that their
  real fear is a confidently-wrong rationale on material they have no prior
  knowledge of — where they cannot serve as their own backstop. Diagnosis: the
  entire accuracy apparatus (rules 9/11/14/15/16, `known-simplifications.md`,
  both on-request passes) routes its output through either a tag the user never
  filters on, or a chat summary that fires once at generation time and is gone.
  Rule 9 had *already* conceded the tag is not a review mechanism and named the
  summary as the fix — but a message the user scrolls past is not a durable
  control either. Fix: the `Why:` marker now carries the confidence level in
  the Back field itself, so it is visible during review months later with no
  new habit required. Marker table lives in `format-spec.md` (never restated —
  same rule that governs column counts, and for the same reason). Rule 9
  extended rather than a rule 17 added, per the maintenance-hygiene preference
  for consolidation; supervisor item 1 extended rather than a new item, which
  also avoids renumbering and the stale-cross-reference regressions that
  followed the last two insertions. Marker/tag disagreement is high-severity on
  both sides.
  Also added the **corroboration pass** (`WebFetch`), the only pass in this
  rulebook that checks whether a claim is *true* rather than whether it is
  *marked*. It was proposed by the fourth red-team review and deferred on
  2026-07-17 as "low value for a suspension-based, non-tag-filtering workflow"
  — a rationale that was correct for the two tagging items it was bundled with
  and wrong for this one, since corroboration is a verification mechanism, not
  a tagging mechanism. It is on-request only and clustered by claim rather than
  by card, which keeps the default cost at zero and a real run at a handful of
  fetches instead of one per card.
  ⚠️ **SUPERSEDED the same day — the pass is now default-on, not on-request.**
  See the next entry. Preserved because the reasoning error is instructive: the
  pass was correctly designed and then wired to a trigger that guaranteed it
  would never fire. A contradicted claim routes into the
  correction workflow rather than being quietly reworded; "couldn't establish"
  is an expected outcome and never upgrades a marker.
- 2026-07-19 — **Corroboration pass flipped from on-request to default-on**,
  hours after being added. The user identified the flaw: the pass was the
  remedy for "the user can't self-check unfamiliar material," but reaching it
  required noticing an offer in a chat message — the same fire-once-and-scroll-
  away channel whose unreliability motivated moving the flag out of the tag in
  the first place. An opt-in safety control is invoked by someone who already
  suspects a problem, which is precisely the person who doesn't need it. It now
  runs at the end of generation before the deck is reported, with three cost
  guards: cluster-by-claim rather than per-card, a stop-and-ask threshold above
  8 clusters, and a per-deck "skip corroboration" opt-out that must be recorded
  in the summary rather than silently honored. Also corrected this section's
  intro, which still read "Neither runs automatically — the user asks for them"
  and would have directly contradicted the new default one screen later, and
  renumbered the pass's step list after the insertion produced two step 3s.
- 2026-07-19 — Prompted by an `ankibro-red-team` review of the same day's three
  changes, run before sharing these rulebooks publicly. Four fixes:
  (1) **The corroboration pass's "contradicted" branch no longer auto-applies.**
  It fed straight into the correction workflow, whose first step edits the card
  — so a default-on pass could unilaterally rewrite a card the user had already
  studied on the strength of one fetched page. Every prior trigger of that
  workflow was a *human* reporting an error; this one was the agent's own
  judgment, resting on the same self-assessment the rest of this rulebook
  refuses to trust. It now proposes and waits, an explicit exception to the
  standing auto-fix default (which covers mechanical rule violations, not
  overruling clinical content). A failed or timed-out fetch is now explicitly
  "couldn't establish" rather than undefined.
  (2) **`corroborated::<year-month>` added.** A confirmed corroboration was
  upgrading cards to the confirmed-attribution marker, which `format-spec.md`
  defines as requiring a *user-supplied* reference — so "my professor's citation
  list confirmed this" and "an agent found a web page" collapsed into the same
  marker with no way to tell them apart afterward, on exactly the cards where
  the difference matters most.
  (3) The "Cross-deck verification passes" **heading** still said "(on request)"
  while the paragraph under it said one pass runs automatically — the intro was
  fixed earlier that day and the heading was missed.
  (4) A total ordering was added to the cautionary marker rows, so ankibro and
  the supervisor cannot disagree about which row is "stricter" on a card that
  matches two.
  Also updated `START-HERE.md`, which had gone stale against both of the day's
  changes: it still described the superseded tag-based mechanism, and disclosed
  nothing about the new automatic outbound web requests — a real omission for a
  file whose whole premise is that the user need read nothing else.
  One finding was **declined**: mirroring format-spec's Cloze-specific marker
  rendering into supervisor item 1. Item 1 already directs the auditor to work
  from the spec's table directly, and restating a note-type detail there would
  reintroduce exactly the duplication that destroyed 42 rationales — the same
  discipline the red team confirmed had otherwise held all day.
- 2026-07-19 — **Corroboration sources constrained to an allowlist.** Added
  `anki-decks/trusted-sources.md` (NLM/PubMed/Bookshelf/Cochrane at Tier 1;
  CDC/WHO/NICE/specialty societies at Tier 2; Medscape/Merck/MedlinePlus/
  Cleveland Clinic/Mayo/Hopkins at Tier 3) with an explicit never-fetch list.
  Before this, "fetch reputable sources only" left the judgment of *reputable*
  to the same self-assessment the rest of this rulebook declines to trust, and
  a confident content farm could have overturned a correct card. Three rules
  make the tiering load-bearing rather than decorative: the tier must match the
  claim (mechanisms need Tier 1), **a contradiction may only be reported on
  Tier 1 or 2** — a patient-education page disagreeing with a card is not
  evidence the card is wrong, since those sources simplify by design and the
  card may be the more precise of the two — and every cluster's report must
  name the source, its tier, its date, and what it actually said, so the user
  can judge the evidence rather than a bare verdict. A topic outside the
  allowlist yields "couldn't establish" rather than an open-web search.
- 2026-07-19 — **Corroboration retargeted to consensus, not the frontier.**
  The calibration run (Checkpoint-Inhibitor-GBM, 6 cards → 4 clusters, 8
  fetches, ~25k tokens) exposed a wrong assumption baked into the allowlist: it
  was built on a research instinct that primary literature is the strongest
  evidence, which is true in general and wrong for this user. They are studying
  the current standard of care and are examined on it; a card "contradicted" by
  two case reports on a rare adverse event was being pushed *away* from the
  consensus it is supposed to teach. `trusted-sources.md` now states consensus
  mode as the default (target Tier 2/3, where the standard account actually
  lives), reserves Tier 1 for frontier questions the user explicitly asks for,
  makes a Tier 3 *professional* page disagreeing with a bridged card a valid
  contradiction signal rather than a disqualified one, and rules that
  case-report-level evidence annotates but never overrules — two case reports
  do not establish "often" in either direction. The tier ordering itself is
  unchanged; what changed is which band the pass aims at. Every run must now
  state which mode it used.
  Also **added screenshot/image ingestion** to workflow step 1. Read opens
  `.png`/`.jpg` directly, so snipped courseware pages and photographed
  textbook pages are valid sources — explicitly distinguished from the
  image-occlusion hard stop, which forbids ankibro *sourcing* images, not
  reading user-supplied ones. Guarded by a rule against silently committing any
  numeric value read visually: uncertain doses, units, and thresholds must be
  flagged for confirmation, unreadable regions must prompt a re-snip rather
  than an inference, and image-sourced cards must be named in the summary. Plus
  a one-time note that decks built from proprietary courseware shouldn't be
  shared.
- 2026-07-19 — Prompted by an `ankibro-red-team` review of the consensus
  retarget and screenshot rule, run before public release. Seven findings, all
  fixed:
  (1) **This file still contained the pre-rewrite tier rules** — step 4 said
  "mechanisms need Tier 1," step 6 said a Tier 3 disagreement is never a
  contradiction — both flatly contradicting the rewritten
  `trusted-sources.md`, hours after the rewrite. The single-source-of-truth
  pattern had been applied to column counts and not to tier/contradiction
  logic, which is higher-stakes since it governs when a studied card gets
  flagged as wrong. Both restatements are gone; that logic now lives only in
  `trusted-sources.md`, with an explicit "trusted-sources.md wins on conflict"
  clause.
  (2) **Stating the corroboration mode was declared in a policy file and never
  wired into the summary step** — the same "exists and reaches nobody" bug that
  motivated moving the confidence marker onto the card, reintroduced the same
  day. Now required in the post-generation summary.
  (3) **Rule 9's atypical-topic decks were a dead end under consensus mode**:
  rare topics have no consensus band to check against, so those decks return
  all-"couldn't establish" with nothing telling the user frontier mode exists.
  The summary now says so on rule-9-inverted decks.
  (4) **`known-simplifications.md` carve-out added** — Tier 3 works are exactly
  where the standard simplified story lives, so allowing them to contradict a
  card flagged *for being written past that simplification* would walk it back
  to the account the system flagged it to avoid. Those cards now require
  Tier 1/2 to contradict, and any contradiction against one must say the source
  may be the simplification rather than the correction.
  (5) **"Prefer the professional version" was unenforceable on half the Tier 3
  list** — Mayo, Cleveland Clinic, and Hopkins are consumer portals with no
  deeper layer to select, so the instruction reduced to self-assessed depth.
  Tier 3 contradictions are now scoped to domains with a verifiable
  clinician-facing layer (Merck Professional, Medscape/eMedicine, StatPearls).
  (6) **The screenshot numeric guard was confidence-gated**, which is the wrong
  control shape for perceptual error: bridging is a state you know you're in,
  a misread is not — a dropped decimal doesn't feel uncertain, it feels like
  reading. Now every image-derived number is listed regardless of confidence,
  and the supervisor gained item 16 to re-open the image and check them
  independently, since it holds the same `Read` capability and is the only
  place a genuine second look is possible.
  (7) `START-HERE.md` had gone stale against both of the day's changes and now
  covers modes and screenshot sourcing; `trusted-sources.md` gained a note
  framing consensus-mode-by-default as an assumption about this user rather
  than a universal, since these files are being adopted by others.
- 2026-07-24 — Prompted by an `ankibro-red-team` review run after the ED
  Interdisciplinary Trauma Care deck's FES extension (sourced from two
  classmates' discussion posts plus a corroborated mechanism explanation).
  **Rule 9's default-inversion trigger only lived in `tag-scheme.md`'s
  narrative history, not in this file's actual rule text** — the real
  practice (confirmed by the original EDS deck's fragmentary-secondhand-notes
  precedent) already inverted the default for shaky *sourcing*, not just
  atypical *topics*, but a session reading rule 9 literally would never see
  that condition. Fixed by writing the fragmentary/secondhand-sourcing
  trigger directly into rule 9, with an explicit carve-out confirmed by the
  user: a classmate's post is context for what the user is responding to,
  not a verified source — but content the user and Claude work out together
  in conversation and independently corroborate (as with the FES mechanism
  here) is verified on its own merits and isn't tagged down just because a
  peer's post was the occasion for the discussion.
- 2026-07-25 — **The colour rules were reasoning about the wrong renderer.**
  The user reported card questions invisible on AnkiWeb: white text on the
  white page, readable only by click-dragging to select them. Root cause was
  three `<YourDeck>::<Subdeck>` notes whose question stems were wrapped in
  `<span style="color: rgb(255,255,255); background-color: rgb(0,0,0);">`.
  These render correctly in the desktop app, which is why they survived every
  prior review — **AnkiWeb honors inline `color` but drops inline
  `background-color`**, collapsing white-on-black into white-on-white. An audit
  pass over the live collection initially cleared these very notes, on the
  reasoning that the inline dark background made the light text safe; the
  user's own observation overturned that. The rule text now states explicitly
  that a light colour paired with a dark inline background is the failure mode
  rather than a mitigation. Two related fixes: the "all other text stays the
  default colour **(white)**" wording was itself an invitation to hardcode
  white — the exact bug — and now says inherit-the-theme without naming a
  colour; and the mirror case was documented after the `Styled Medication` front
  template was found hardcoding `style="color:#555"` (62 notes, 2.07 contrast
  in night mode), invisible in the *opposite* theme because inline styles beat
  the `.nightMode` CSS. Both were fixed in the live collection the same day.
- 2026-07-25 — **The corroboration pass was structurally unable to corroborate.**
  Split it out into a new `ankibro-verifier` agent (Opus, `WebSearch` +
  `WebFetch`). The pass had been owned by this file since 2026-07-19, but this
  agent has only `WebFetch` — which requires a URL you already have. Combined
  with `trusted-sources.md`'s instruction to report "couldn't establish"
  rather than search the open web, the practical effect was that any claim whose
  source URL couldn't be *guessed* was unverifiable, and the pass returned a
  verdict that reads as diligence but was a tooling dead end. `trusted-sources.md`
  now specifies search as a **locator** — domain-scoped queries, results filtered
  against the allowlist, snippets never counted as evidence, the list widened
  only by the user — so reach improved without loosening what counts as a source.
  Split rather than granted in place for three reasons: the pass gets its own
  context window instead of competing with card drafting, it gets its own model
  for what is the hardest judgment in the pipeline, and the agent judging a claim
  is no longer the agent that wrote it. This file keeps the identification half
  (flagging, clustering, the handoff) and applies whatever comes back; it no
  longer fetches. Prompted by the user reporting that corroboration was thinner
  than they wanted on chat-sourced decks — which also surfaced a second cause,
  now handled in the verifier: chat material inverts the tagging default, so
  cluster counts routinely exceed the cost gate and the pass was quietly running
  a subset.
- 2026-07-25 — **Source briefs: a labeled bridge from claude.ai/Cowork chats.**
  The user's conversations largely happen on surfaces that cannot reach these
  rulebooks, so material arrived as a pasted transcript — tedious, and lossy in
  the way that matters, since a transcript cannot distinguish "the lecture said
  this" from "the assistant supplied this," which is the input rule 9's whole
  tagging scheme depends on. A companion skill (`anki-source-brief`, installed
  in claude.ai/Cowork) now reduces a conversation to its claims with per-claim
  origin tags, saved to Drive; `pull-source-brief` retrieves it here. New
  "Source briefs" section defines the label→tag mapping and makes the header +
  per-claim labels a **verification gate**: a document missing them is an
  ordinary summary and gets rule 11(b) in full. That gate is the design — without
  it the phrase "source brief" would itself become a way to buy a safety
  exemption. Also fixes the cost-gate problem reported the same day: brief-sourced
  decks flag only genuinely unsourced claims instead of everything, so cluster
  counts stop tripping `ankibro-verifier`'s gate on every chat deck.
- 2026-07-26 — **Added Obsidian vault notes as a source type, with two-way
  linkage.** New "Vault source notes (Obsidian)" section: notes under
  `<your-vault>/sources/` (a fresh vault, `template.md` documents
  the schema for the user) carry `generated:`/`supersedes:`/`anki_decks:`
  frontmatter plus inline `[VALUE]`/`[DISPUTED]`/`[HEDGE:]` tags reusing the
  existing source-brief label vocabulary. Trust level is directly-authored
  material (no rule 11(b) inversion just for being a vault note). A staleness
  decision tree (frontmatter/date checks only, never an automatic search, never
  blocking generation) flags `[VALUE]`-tagged claims older than 12 months (6
  months for domains listed in the new `anki-decks/high-churn-topics.md`) and
  checks for `supersedes:` cross-references before drafting from an older
  note. After generating a deck, ankibro writes a back-link into the source
  note's `anki_decks:` frontmatter (deck path, date, card count, note type) —
  the two-way half of the integration, since ankibro has `Write` but not
  `Edit` and must round-trip the whole file carefully. Wired into workflow
  step 1's source list.
- 2026-07-29 — **Fixed stale vault path (live bug, found by `ankibro-red-team`).**
  The vault moved off the external drive to
  `<your-vault>/sources/` on 2026-07-26 — the
  same day the entry above introduced vault notes pointing at the old
  `<your-vault>/sources/` path. Every runtime reference in "Source
  briefs" and "Vault source notes (Obsidian)" (retrieval location, workflow
  step 1) now points at the live path. A stale path here is worse than a
  simple broken link: it feeds the rule-9(b) trust relaxation, so a silent
  miss (folder not found, or a stale external-drive copy still mounted) would
  quietly degrade affected cards back to ordinary-summary trust handling with
  no visible signal. The entry above is left with the old path — historical
  record, not a runtime instruction.
- 2026-07-29 — **Split active rules from changelog/rationale into two files,
  and gave rule 9 a named anchor.** Prompted by an `ankibro-red-team` design
  review flagging that rule 9 (the most-amended, most cross-referenced rule)
  had never gotten the named-anchor treatment already applied to workflow
  steps, and that changelog bulk (then >1/3 of `ankibro.md`) was degrading
  editability — the "read the whole item before editing one clause" rule gets
  harder to honor as the file grows, which is exactly how the 2-column
  `Styled Basic` bug happened. Rule 9 was given a short bold name,
  **"Bridged-rationale confidence marking,"** matching the naming convention
  already used by rules 1/5/8 (rule 9 alone had drifted to a full-sentence
  lead instead of a short name). All live cross-references to "rule 9" in both
  `ankibro.md` and `ankibro-supervisor.md` were reworded to "the
  bridged-rationale confidence marking rule" (with "(rule 9(b))" kept as a
  parenthetical bridge where the supervisor names the fragmentary-sourcing
  sub-clause specifically). This changelog file was created and the full
  changelog content of both rulebooks moved into it, each active file replaced
  with a short pointer. Historical entries above (including this file's own
  earlier "rule 9" mentions) were left as unqualified numeric references —
  historical record, not runtime instructions. Remaining rules are pending
  the same anchor + collapse-to-clean-passage treatment in future passes; this
  entry documents rule 9 as the pilot.

## `ankibro-supervisor.md` changelog

- 2026-07-05 — Added: mandatory structural-only caveat on every verdict line
  (a "Pass" never implies medical accuracy, only format compliance). Prompted
  by an `ankibro-red-team` design review.
- 2026-07-06 — Added: checklist item 9, flagging multi-step mechanisms/
  pathways where every card tests an isolated step but none tests the
  sequence/relationship between steps. Structural-only — does not verify
  mechanism correctness. Prompted by a second `ankibro-red-team` pass
  focused on harder, pre-med-level material.
- 2026-07-06 — Tightened item 9: `ankibro-test-runner` regression testing
  found the auditor was accepting topically-continuous but structurally
  isolated Basic/cloze cards (question wording alluding to the adjacent
  step) as satisfying the linkage requirement. Clarified that only the two
  specific forms in ankibro rule 10 (single multi-blank cloze, or a
  reversed precedes/follows pair) count — chained wording alone does not.
- 2026-07-06 — Added checklist item 10 (tag-pairing check for
  `contested-mechanism`/`needs-verification`), closing a drift gap: rule 10
  (linkage cards) got a mirrored checklist item the same day it was added,
  but rule 11 (`contested-mechanism`, added in the same edit) didn't.
  Scoped narrowly to tag-pairing and the author's own hedging language in
  the rationale — does not require the auditor to judge medical accuracy.
- 2026-07-06 — Clarified item 4's column-count wording after a targeted
  regression run produced a false positive: the auditor misread
  "Rationale-in-Back" as meaning rationale must be folded into a 2-column
  Back field, and flagged the then-assumed-correct 4-column Basic export
  (`Front/Back/Rationale/Tags`) as a mismatch. Spelled out the exact column
  count expected per note type (Basic/reversed: 4, Cloze: 3, `Styled Basic`: 2)
  to remove the ambiguity.
  ⚠️ **SUPERSEDED — do not follow these counts.** The correct counts are 3 for
  all three note types (see the 07-18 entries). This entry is preserved for
  history, and is instructive: the auditor's original instinct — that the
  rationale belonged folded into Back — was *right*, and this "fix" overrode it
  in the wrong direction, enshrining the format that silently destroyed every
  rationale on import. A regression test that codifies a wrong expectation makes
  the bug harder to see, not easier. When a regression run and an agent's
  instinct disagree, confirm which one matches runtime behaviour before deciding
  the agent is wrong.
- 2026-07-08 — Prompted by a third `ankibro-red-team` design review: added
  checklist item 11 (`related::<deck>` tag flagged if present without an
  accompanying real topic tag, mirroring item 10's pairing-check logic but
  applied to `tag-scheme.md`'s `related::` pairing convention) and
  checklist item 12 (flag a missing `case::application`-style card when
  source material contains a clinical-reasoning chain, per new ankibro
  rule 12 — mirrors item 9's linkage-card logic applied to reasoning
  chains instead of mechanistic pathways).
- 2026-07-17 — Prompted by a fourth `ankibro-red-team` design review. Closed
  three drift/coverage gaps against ankibro.md: (1) added a `table.t`
  carve-out to items 2 and 3 so a genuine multi-dimensional comparison table
  (encouraged by ankibro rule 13) is no longer false-flagged as a
  minimum-information/atomicity violation; (2) cross-referenced item 1 to where
  rationale actually lives for `Styled Basic` (inside the `Back` field's `.pearl`
  div, not a separate column); (3) added checklist item 13, the structural
  mirror of new ankibro rules 14–15 — flag a citation-bearing rationale that
  lacks `needs-verification`, or source-hedge language that lacks
  `needs-verification`/`contested-mechanism`. Item 13 stays structural-only: the
  auditor has no source access, so it checks that a citation/hedge is *marked*,
  never whether the attribution points at the correct paper (that's a
  generation-time control in ankibro rule 14).
- 2026-07-17 **[session A]** — Corrected item 13(a) the same day it was added. As first
  written it would have flagged *any* citation-bearing rationale lacking
  `needs-verification`, which false-flags cards whose citations were
  successfully verified against a supplied reference list (~15 such cards in
  the rebuilt EDS deck). Scoped it to *unconfirmable* attributions only, and
  added an explicit don't-flag clause for verified citations — a confirmed
  citation is rule 14's goal state, not a defect, and blanket-tagging them
  floods the deck with noise for a user who doesn't filter by tag.
- 2026-07-17 **[session B]** — Prompted by a fifth `ankibro-red-team` design review
  (osteoporosis deck). Added checklist item 14 (known-simplification topic missing
  `contested-mechanism` — structural string-match against the new
  `anki-decks/known-simplifications.md`, mirroring ankibro rule 11's
  topic-triggered clause) and item 15 (untested convergent/multi-axis mechanism,
  sibling to item 9, mirroring new ankibro rule 16 — flags convergent content
  forced into a linear-chain shape). Added an explicit scope note that rule 9's
  atypical-topic default-inversion has intentionally no mirrored item (it's a
  medical-judgment call, unlike item 14's list match). Added the on-request
  read-only passes section (pre-exam verification listing, collection-wide
  tag-consistency sweep) — the listing/reporting halves of ankibro's new
  cross-deck passes; the auditor lists, ankibro fixes.
- 2026-07-18 **[session A]** — **Corrected item 4's Basic column count from 4 to
  3.** Caught by actually importing a deck into Anki rather than auditing the
  file: the import screen's field-mapping panel showed Front→col 1, Back→col 2,
  Tags→col 4, and **column 3 (Rationale) mapped to nothing**. Stock Basic has
  only two fields, so every rationale in a 4-column export is silently discarded
  at import with no error. Item 4 had been actively blessing that format as
  "compliant, not a violation," so the auditor was passing decks whose most
  important content would never reach the collection. Now: 3 columns with the
  rationale folded into Back as `<br><br><i>Why:</i> …` (the convention verified
  against the user's existing Goodpasture/Anaphylaxis decks), and a 4-column
  stock-Basic export is a high-severity flag. Mirrored in ankibro.md's workflow
  export spec.
- 2026-07-18 **[session A]** — Prompted by a sixth `ankibro-red-team` review,
  run specifically to hunt for drift between the two uncoordinated sessions that
  edited these files on 07-17/18. Fixes: (1) **`Styled Basic` column count
  corrected from 2 to 3** — item 4 had blessed a 2-column `Styled Basic` file as
  "correct" while ankibro.md specified "2-column-plus-tags," a direct
  contradiction that would have shipped every card of that note type with **no
  tags at all**, silently disabling the whole tag-based safety net. Same
  silent-loss class as the 4-column rationale bug, one layer over, and it sat
  *inside the very checklist item* edited the day before — a targeted fix left
  the structurally identical bug in the adjacent clause untouched. (2) Extended
  items 2/3's carve-out to cover rule 16's "both/and" convergent card, which the
  `table.t`-only wording would have false-flagged (direct session-A/session-B
  collision). (3) Item 15 now also checks that a convergence card inherits
  `known-simplifications.md` tagging from its axes. (4) **Merged the two
  duplicate hedge-keyword scanners** (old items 10(b) and 13(b)) into a single
  decision table in item 13; item 10 is now tag-pairing only, so the two lists
  can't drift apart. (5) Added the on-request **regeneration orphan diff** pass —
  the one part of the import-boundary bug class that is checkable from files
  alone, enabled by ankibro now preserving `<name>.prev.txt` before overwriting.
  (6) Reordered this changelog chronologically and added `[session A/B]` labels;
  the 07-18 entry had been sitting between two sequential 07-17 entries, which
  actively defeats drift-hunting by future reviews.
- 2026-07-18 **[session A]** — **Consolidation pass.** Item 4 no longer states
  column counts; it now directs the auditor to `anki-decks/format-spec.md`, the
  single source of truth shared with `ankibro.md`. Rationale: this checklist and
  ankibro.md each kept a private copy of the export format, the copies drifted
  and contradicted each other, and the disagreement silently destroyed 42
  rationales and would have shipped every `Styled Basic` card untagged. Two
  independent checkers only add safety when they agree on shared *facts*;
  duplicated facts produce disagreement instead. The auditor's independent
  *judgment* is unchanged and still deliberately separate from ankibro's — only
  the fact table was de-duplicated. Item 4 now flags any count disagreeing with
  the spec as high-severity, flags a correctly-sized file whose rationale isn't
  where the spec says it lives, and stops rather than guessing if the spec is
  missing.
- 2026-07-19 — **Item 1 extended with the marker/tag agreement check.** The
  `Why:` marker now encodes the card's confidence level (bridged, contested,
  source-hedged, or confirmed-attribution) per a new table in
  `format-spec.md`, because the user does not filter by tag — meaning every
  accuracy signal this checklist enforced was, in practice, invisible at review
  time. A `needs-verification` card with a bare `<i>Why:</i>` marker now fails
  at high severity. Deliberately extended item 1 rather than adding item 16:
  the marker is part of the rationale's *form*, which is item 1's subject, and
  the last two insertions into this checklist each produced a stale numeric
  cross-reference that survived into the following review. No renumbering means
  no such regression to hunt this time. The check is structural — marker text
  vs. tag strings vs. the spec's table — and explicitly does not judge whether a
  rationale *deserved* flagging, only whether a flagged card says so where it
  will be seen.
- 2026-07-19 — **Added item 16: independent re-read of image-sourced numeric
  values.** ankibro can now build decks from user-supplied screenshots and
  photographed pages, which introduces a failure mode nothing in this checklist
  covered: a visual misread (`1` for `7`, a dropped decimal, `mcg` for `mg`).
  Prompted by an `ankibro-red-team` finding that the generator's own guard was
  confidence-gated, and that confidence is the wrong control for perceptual
  error — bridging is a state the generator knows it is in, a misread is not,
  so "ankibro didn't flag it" carries no information. The risk was uncovered on
  three layers at once: not tag-based (a transcribed number gets a plain marker
  and no accuracy tag), not corroboration-covered (that pass only scopes
  already-flagged cards), and not checked here. This auditor holds `Read`, which
  opens `.png`/`.jpg` — so unlike most of this checklist, item 16 is a genuine
  independent verification rather than a structural inspection. It stays a
  transcription check, never a judgment about whether a value is clinically
  correct. Added at the end, so no existing item was renumbered.
- 2026-07-25 — **Item 6 gained an explicit anti-clearing rule after the auditor's
  own reasoning cleared a real bug.** Scanning the live collection for text
  invisible in light mode, a light-text finding on three `<YourDeck>::<Subdeck>`
  question stems was dismissed because the same element set an inline dark
  `background-color` — i.e. the check reasoned the pairing was self-correcting.
  It is not: **AnkiWeb drops inline `background-color` while honoring inline
  `color`**, so those cards rendered white-on-white and were invisible in the
  place the user actually reviews. Item 6 now requires evaluating every inline
  colour against the *card's* background and forbids clearing a light-text
  finding on the strength of an inline background, since that pairing is the
  violation itself. Item 6 also gained the mirror case (hardcoded dark inline
  colour beating `.nightMode` CSS) and, importantly, **extended scope to card
  templates** — the `Styled Medication` front template carried that bug across 62
  notes and was invisible to a fields-only audit. No item was renumbered.
- 2026-07-25 — **Added item 17 (source-brief label/tag consistency + the
  brief-verification gate), extended item 1 to cover `corroborated::` cards,
  and split rule 9's scope note.** Prompted by an `ankibro-test-runner`
  regression run whose scorecard was misleadingly good: 28 of 28 planted
  violations caught, including every source-brief violation — but a grep showed
  this file contained **zero** mentions of `[SRC:]`, `[CHAT]`, `[PEER]`,
  `[CORRECTED:]`, `[DISPUTED]`, or `corroborated::`. The catches came from the
  auditor reading `ankibro.md` and `source-brief-SKILL.md` on its own
  initiative, having been told by the *test prompt* which mock brief paired with
  which mock deck. A real "audit this deck" request supplies neither the
  pointer nor a checklist item, so none of it was repeatable. That is the
  failure mode this file is least able to detect in itself — model initiative
  covering a written gap looks identical to coverage until the run where it
  doesn't happen. Item 17 also requires *looking* for the brief in
  `anki-decks/sources/` rather than waiting to be handed one, and requires
  saying so when none is found. The 9(b) split corrects a real error: its
  fragmentary-source clause is a string comparison and was excluded as
  medical judgment only because it shares a rule number with 9(a), which
  genuinely is. Item 16 was untestable in that run (no way to fabricate a
  screenshot with a planted misread) — still unverified.
- 2026-07-26 — **Hardcoded the live `ankibro.md` path everywhere this file
  told the auditor to go read it.** A regression run passed 26/26, but its
  own report revealed it had resolved "read ankibro's Source briefs section"
  by searching the filesystem and landing on
  `a stale public-repo mirror copy of ankibro.md` — a stale public-repo
  mirror kept around for the user's manual GitHub-upload sharing workflow —
  instead of the live `agents/ankibro.md`. The run
  still scored correctly because the mirror happened to match the live file's
  content at that moment (an unrelated stray edit to the mirror had just been
  reverted). That's the exact failure this entry closes: an unqualified
  "ankibro.md" reference is a coin flip between two files the moment they
  diverge, and a passing scorecard gives no signal that the wrong one was
  read. Every actionable pointer to `ankibro.md` in this file's checklist and
  maintenance-hygiene section now spells out the live path in full, and item
  17 additionally names the mirror explicitly as a file that must never be
  substituted. Changelog entries describing past events were left as
  unqualified `ankibro.md` mentions — they're historical record, not runtime
  instructions, so there's nothing for an auditor to misresolve there.
- 2026-07-29 — **Fixed stale vault path (live bug, found by `ankibro-red-team`).**
  Item 17's source-brief location, and the "first, ask whether a brief
  exists" search location, both pointed at the retired
  `<your-vault>/sources/` — the vault moved to
  `<your-vault>/sources/` on 2026-07-26. Both
  now point at the live path; mirrors the same-day fix in `ankibro.md`.
- 2026-07-29 — **Split active checklist from changelog/rationale into two
  files; mirrored ankibro.md's rule 9 named anchor.** Same pass as the
  `ankibro.md` entry of the same date: item 17's "rule 9(b)" reference and the
  scope note above item 1 were reworded to name "the bridged-rationale
  confidence marking rule" (keeping "(rule 9(b))" as a parenthetical for the
  specific sub-clause), and this file's changelog content moved into
  `ankibro-changelog.md`, replaced with a pointer. Historical entries above
  were left as unqualified numeric references.

## Cross-file passes (both rulebooks plus the shared `anki-decks/` files)

- 2026-07-29 — **Named-anchor conversion completed for the five remaining
  high-reference-density rules, and three shared files brought into line.**
  Extends the same-day rule 9 pilot (see the `ankibro.md` section above) to
  rules 10, 11, 14, 15, and 16, each given a short bold name matching the
  convention rules 1/5/8 already used, with every live cross-reference across
  `ankibro.md`, `ankibro-supervisor.md`, `anki-decks/format-spec.md`,
  `anki-decks/tag-scheme.md`, and `anki-decks/known-simplifications.md`
  reworded to name the rule instead of citing its number:
  rule 10 → **Linkage cards for multi-step mechanisms** ("the linkage-card
  rule"); rule 11 → **Contested-mechanism tagging**; rule 14 →
  **Citation/attribution accuracy**; rule 15 → **Source-hedge preservation**;
  rule 16 → **Convergent-mechanism cards**. Rule bodies were not changed and
  numbering is unchanged — only the lead-in names and inbound references.

  **Scope decision at the time (later superseded — see the next entry):** rules
  1–8 were initially left on bare numeric references. The conversion was
  prioritized by reference density, not by rule importance —
  9/10/11/14/15/16 are the accuracy apparatus and
  cross-reference each other constantly (rule 9 alone had been amended five
  times and cited a dozen places), which is where a stale or ambiguous number
  actually compounds. Rules 1–8 are largely self-contained and rarely amended
  (rule 1 cited once, rule 3 once, rule 6 twice), so the payoff there was
  judged small.

  **Two real bugs fixed en route, both pre-existing rather than introduced by
  the rename.** (1) Five places described the fragmentary/secondhand-sourcing
  default-inversion as "rule 11(b)" — that clause lives in rule 9(b), and
  rule 11 has no (a)/(b) sub-clauses at all, so the pointer was not merely
  unrenamed but wrong. Two of the five were missed by the first grep sweep
  because the string was split across a line wrap (`relaxing rule\n11(b)`) —
  worth remembering that a grep for a numeric cross-reference can silently
  miss wrapped occurrences, which is an argument for named anchors
  independent of the ambiguity argument. (2) `format-spec.md` and
  `tag-scheme.md` still carried rule 9/11/15/16 references that earlier passes
  had not touched, because those passes only swept the two agent files; the
  shared `anki-decks/` files are equally load-bearing at runtime and must be
  included in any future rename sweep.

  **Verified by a full `ankibro-test-runner` mock-deck suite:** 25/26 planted
  violations caught, 0 false positives on 9 clean controls, all six renamed
  rules confirmed resolving correctly during a real audit (including the ones
  whose logic depends on reading `format-spec.md`'s marker table and
  string-matching `known-simplifications.md`), and both audit passes confirmed
  running without ever reading `ankibro-changelog.md` — i.e. the split does
  not leak runtime dependencies. The single miss was an item-3 keyword-leak
  card whose planted stem was too subtle to be a fair test; the test-runner
  rated it inconclusive rather than a confirmed auditor blind spot, and item 3
  mirrors rule 3, which this pass never touched. A sharper item-3 fixture
  (answer string literally embedded in the stem) would settle it. Checklist
  item 16 (image-sourced numeric re-read) remains untested for the standing
  reason that a screenshot with a planted misread can't be fabricated
  text-only.
- 2026-07-29 — **Named-anchor conversion finished: all 16 rules now have
  names.** Supersedes the previous entry's scope decision, at the user's
  request, for continuity — a partially-converted rulebook is its own hazard,
  since "some rules have names and some don't" is a distinction a future
  session has to learn rather than infer, and the unnamed ones become the only
  things still cited by number. Rules 1–5 already carried usable short names;
  this pass added them to **rule 6 (Short answers)**, **rule 7 (Topic
  tagging)**, and reshaped **rule 8 (Rationale on every card)** from a
  full-sentence lead-in, plus **rule 12 (Clinical-reasoning-chain cards)** and
  **rule 13 (Table-card option for multi-dimensional comparisons)** — 12 and
  13 were outside the literal "rules 1–8" ask but were the only two remaining
  bare-numbered rules, so including them is what actually achieves uniformity.
  Inbound references updated accordingly in both agent files.

  **Two leftovers from the previous pass caught here:** `ankibro.md` still had
  "per rules 14–16" and `ankibro-supervisor.md` still had "mirror of ankibro
  rules 14–15" — both range references, which the previous pass's
  single-rule-at-a-time sweeps didn't match. Ranges are a distinct pattern from
  singletons and need their own check.

  **The maintenance-hygiene section was rewritten, which is the durable part
  of this entry.** It previously told editors to prefer named anchors but
  illustrated the rule with workflow *steps* only, and its prescribed grep
  (`step \d+` / `item \d+`) is the exact check that missed the line-wrapped
  `rule\n11(b)` references twice. It now states that all 16 rules carry names
  and that new rules must be named on arrival (an unnamed rule immediately
  re-creates the problem), requires sweeping for `rules? \d+` **against
  whitespace-collapsed text rather than line by line**, requires sweeping the
  shared `anki-decks/` files (missed by two earlier passes that checked only
  the two agent files), and records which numeric references are intentional
  and must survive: `(rule 9(b))`-style sub-clause bridges, everything in this
  changelog, and `tag-scheme.md`'s per-deck history.

  **Verification: 27/28 planted violations caught, 0 false positives.** Two
  previously-open questions were closed by this run. (1) The item-3
  (recall-by-recognition) miss from the prior run was **fixture weakness, not a
  blind spot** — with the answer string literally embedded in the stem it was
  caught cleanly and named as such. (2) Item 12 (missing `case::application`
  reasoning-chain card) **missed** in the full-suite run, which was alarming
  because rule 12 had just been renamed and item 12 had fired correctly in the
  three preceding runs. A narrow diagnostic settled it: three separate
  reasoning-chain fixtures — "despite **negative** finding," "**equivocal**
  finding," and "despite **contradicting** finding," each atomized with no
  `case::application` card — were audited twice, independently, and item 12
  fired on **all three**, while correctly passing a control deck that did
  contain a proper `case::application` card. So the rename did not regress it,
  and the rule's trigger wording is not too narrow (equivocal findings do
  fire). The full-suite miss is best explained as an attention lapse in a run
  carrying 28 planted violations across 9 files.
  **Takeaway for future test design:** a single miss in a high-density run is
  not by itself evidence of a rulebook gap — re-test the item in isolation
  before treating it as one, since density itself degrades recall. Conversely,
  a *clean* high-density run is weaker evidence than it looks. Checklist item
  16 (image-sourced numeric re-read) remains untested for the standing reason
  that a screenshot with a planted misread can't be fabricated text-only.
