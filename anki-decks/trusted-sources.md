# Trusted sources for the corroboration pass

**ankibro must read this file before any WebFetch in the corroboration pass, and
must not fetch a domain that isn't covered here.** An allowlist is what turns
"corroborate this" from search-engine roulette into a repeatable check. Without
one, a confident-sounding content farm can overturn a correct card.

> **If you adopted these rulebooks from someone else, read this first.** The
> consensus-mode default below is a stated assumption about the *user*, not a
> fact about how corroboration ought to work. It was chosen for someone studying
> toward standardized clinical exams, who wants the settled account rather than
> the research frontier. If your material is frontier-adjacent — a research-heavy
> course, an unusual specialty, work past standard-of-care review depth — flip
> the default to frontier mode, or you will get systematically weaker results
> with no signal telling you why. This is a dial, and it is set for one person.

## What this pass is for (read this before the tier table)

**The goal is the consensus account, not the research frontier.** The user is
studying to be examined on the current standard of care — what a competent
clinician is expected to know and what standardized exams test. They want that
consensus *with its reasoning attached*, and reasonably current, but they are
not adjudicating open questions.

This has a concrete consequence: **more evidence is not automatically better
evidence for this purpose.** A 2023 case report is stronger evidence *about the
frontier* and weaker evidence *about the consensus* than a current reference
chapter. Corroborating a nursing-exam card against two case reports can make the
card less aligned with what's actually taught, not more.

So the tiers below rank evidential strength — that ordering is real and
unchanged — but **the pass aims at the consensus band by default.**

### Start at StatPearls (first-line default)

**In consensus mode, check StatPearls / NCBI Bookshelf first, before anything
else.** Not because it outranks the tiers below — because it is the best
*starting* point on every axis that actually costs you something:

- **Open access.** No paywall, no abstract-only dead end, no "corroborate from a
  preview" trap. What you fetch is what you can read.
- **Clinician-facing at the right depth.** It carries mechanism-level
  physiology alongside the clinical account, which is the exact band most
  flagged cards need — deeper than a patient portal, less frontier-skewed than
  a primary study.
- **Consistently structured and dated.** Every chapter shows its update date,
  so currency is checkable rather than guessed.
- **Cheap to search.** Chapters are stable, findable by topic, and reusable.

Only move outward when StatPearls doesn't cover the claim or doesn't go deep
enough: to Tier 2 guidelines for standards and thresholds, to Merck
Professional / Medscape for clinical detail it lacks, or to Tier 1 primary
literature when the question is genuinely frontier (and then only in frontier
mode).

**Never guess a Bookshelf ID.** Search, then fetch what you actually found. A
guessed `NBK` number that 404s is a wasted call, and several were wasted this
way on 2026-07-19.

**Record chapter URLs you had to hunt for.** Discovery, not corroboration, is
what makes this pass expensive — one run spent 40 fetches on 17 cards, most of
it locating sources rather than reading them. When you find the right chapter
for a topic, note the URL in the deck's report so the next pass on that topic
starts from it instead of searching again.

### Consensus mode (the default)

- **Target Tier 2 and Tier 3** — guidelines, specialty-society statements, and
  current clinical reference works. That band *is* the standard of care.
- **A Tier 3 reference disagreeing with a bridged card is a real signal**, not a
  disqualified one. It usually means the card drifted from the standard account,
  which is exactly what this pass exists to catch.
- **Case reports and small series never overturn a card in this mode.** They may
  be reported as a documented exception worth a note; they do not rewrite the
  consensus answer. Two case reports do not establish "often," in either
  direction.

### The known-simplifications exception (do not skip this)

**A card already tagged `contested-mechanism` because its topic is listed in
`known-simplifications.md` may NOT be contradicted on a Tier 3 source.** For
those cards, a contradiction requires **Tier 1 or Tier 2**, even in consensus
mode.

The reason is structural, not cautious. `known-simplifications.md` is a list of
topics where the standard simplified story diverges from the more accurate one —
and Tier 3 reference works are *precisely where the standard simplified story
lives*. So running consensus-mode corroboration against such a card has a
predictable failure: the Tier 3 page states the simplification, the card
"disagrees" with it, and the disagreement gets reported as if the card were
wrong. It isn't. It was deliberately written past that simplification. Treating
that as a correction would walk the card back to the exact account the system
flagged it to avoid.

When you do report a contradiction against a `known-simplifications`-tagged card
on any source, **say so explicitly in the report**: state that this card
intentionally carries a more complete account than the standard simplified
version, and that the source may be the simplification rather than the
correction. Never present it as a symmetric disagreement — the user is often
reading it on unfamiliar material and has no way to spot the asymmetry
themselves.
- **Prefer recently reviewed pages.** Note the review/update date where shown; a
  reference chapter last revised a decade ago is a weak confirmation of current
  practice.

### Frontier mode (only when the user asks)

Target Tier 1. Use when the user explicitly wants the current edge, wants a
genuinely disputed mechanism resolved, or is working on material beyond standard
curriculum depth. Say which mode you ran in, every time.

## Tier 1 — primary and systematic

Strongest evidence about *what is known*; weakest about *what is taught*. Default
to these only in frontier mode.

- **PubMed / PubMed Central** (`pubmed.ncbi.nlm.nih.gov`, `pmc.ncbi.nlm.nih.gov`)
  — prefer reviews and systematic reviews over single primary studies.
- **NCBI Bookshelf / StatPearls** (`ncbi.nlm.nih.gov/books`) — peer-reviewed
  reference chapters. Note that StatPearls straddles Tier 1 and Tier 2: it is
  peer-reviewed but written as a clinical reference, which makes it unusually
  well suited to consensus mode.
- **Cochrane Library** (`cochranelibrary.com`) — systematic reviews.

## Tier 2 — guidelines and public-health authorities

**Primary target in consensus mode.** Best for standards of care, diagnostic
criteria, thresholds, and epidemiology.

- **CDC** (`cdc.gov`), **WHO** (`who.int`), **NIH / NLM** (`nih.gov`, `nlm.nih.gov`)
- **NICE** (`nice.org.uk`)
- **Specialty societies** — AHA/ACC, ADA, KDIGO, IDSA, APA, ACOG, ACR and
  equivalents. Prefer the society whose specialty owns the topic.

## Tier 3 — clinical reference works

**Also a primary target in consensus mode.** These are where the standard
account actually lives for most nursing and early-clinical material.

- **Merck Manual** (`merckmanuals.com`) — use the **professional** version;
  it is the closest single match to the depth this system targets
- **Medscape / eMedicine** (`medscape.com`, `emedicine.medscape.com`)
- **Mayo Clinic** (`mayoclinic.org`), **Cleveland Clinic**
  (`my.clevelandclinic.org`), **Johns Hopkins** (`hopkinsmedicine.org`)
- **MedlinePlus** (`medlineplus.gov`)

⚠️ **Only some of these have a real professional layer, and the distinction
matters — do not judge it by feel.**

- **Merck Manual** publishes genuinely separate trees (`/professional/` vs.
  `/home/`) — checkable from the URL. **Medscape/eMedicine** and **StatPearls**
  are clinician-facing by default.
- **Mayo Clinic, Cleveland Clinic, and Johns Hopkins** are consumer health
  portals. They do **not** generally offer a deeper professional version to
  select. Do not tell yourself you found "the professional page" on these — that
  is a self-assessment with no structural signal behind it, and this system
  distrusts exactly that kind of judgment everywhere else.

**Consequence for contradictions:** a Tier 3 source may only be used to report a
contradiction when it comes from a domain with a verifiable clinician-facing
layer — **Merck Professional, Medscape/eMedicine, or StatPearls.** The consumer
portals remain useful for *confirming* a plain factual claim, but a disagreement
with one of them is "couldn't establish," not a contradiction. A patient-education
page is simplified by design, and its simplification may be the very thing
`known-simplifications.md` exists to flag.

## Never fetch

- Content farms and SEO health sites, AI-generated summary sites, essay mills
- Forums, Reddit, Quora, Wikipedia (fine for orientation, never as the
  corroborating source of record)
- Any site whose authorship, date, or editorial process you cannot identify
- Anything behind a paywall you cannot actually read — never corroborate from an
  abstract or preview and describe it as if you read the source

## Rules for using this list

1. **State your mode.** Say whether you ran consensus mode (default) or frontier
   mode, so the user can weigh the result.
2. **Match the source to the claim.** Standard-of-care and criteria → Tier 2.
   Mechanism and rationale at curriculum depth → Tier 3 professional pages or
   StatPearls. Frontier questions → Tier 1, on request.
3. **A contradiction needs a source in the mode you're running.** In consensus
   mode, a Tier 2 or Tier 3 professional source disagreeing is sufficient to
   *report* a contradiction. In frontier mode, Tier 1. **Never auto-apply a
   correction in either mode** — the contradicted branch proposes and waits.
4. **Case-report-level evidence annotates; it does not overrule.** If the only
   thing you find is one or two case reports, that is "couldn't establish" for
   consensus purposes, however interesting the finding.
5. **Name the source in the summary, every time.** State the source, its tier,
   its date, and what it actually said — not just "confirmed." A claim confirmed
   by a patient-education page must not look identical to one confirmed by a
   society guideline.
6. **If the topic falls outside everything here** — say so and report "couldn't
   establish." Do not go hunting on the open web because the allowlist came up
   short.

## Adding sources

Append with the domain, what it's good for, and which tier. Prefer adding a
specialty society for a field studied often over adding another general
reference work.
