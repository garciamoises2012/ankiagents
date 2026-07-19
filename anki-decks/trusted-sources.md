# Trusted sources for the corroboration pass

**ankibro must read this file before any WebFetch in the corroboration pass, and
must not fetch a domain that isn't covered here.** An allowlist is what turns
"corroborate this" from a search-engine roulette into a repeatable check. Without
one, a confident-sounding content farm can overturn a correct card.

This file is a starting point, not scripture — add sources you trust, remove ones
you don't. The tiering matters more than the specific list.

## Tier 1 — primary and systematic

Best evidence for a mechanistic or contested claim. Prefer these whenever the
question is *why* something happens.

- **PubMed / PubMed Central** (`pubmed.ncbi.nlm.nih.gov`, `pmc.ncbi.nlm.nih.gov`)
  — peer-reviewed literature. Prefer reviews and systematic reviews over single
  primary studies for card-level claims; a single small study is not a consensus.
- **NCBI Bookshelf / StatPearls** (`ncbi.nlm.nih.gov/books`) — peer-reviewed
  reference chapters, free, and unusually good for mechanism-level detail.
- **Cochrane Library** (`cochranelibrary.com`) — systematic reviews, especially
  for "does this treatment actually work" questions.

## Tier 2 — guidelines and public-health authorities

Best for standards of care, diagnostic criteria, thresholds, and epidemiology.

- **CDC** (`cdc.gov`), **WHO** (`who.int`), **NIH / NLM** (`nih.gov`, `nlm.nih.gov`)
- **NICE** (`nice.org.uk`) — clinical guidelines
- **Specialty societies** — e.g. AHA/ACC (cardiology), ADA (diabetes), KDIGO
  (renal), IDSA (infectious disease), APA (psychiatry), ACOG (obstetrics),
  ACR (rheumatology). Prefer the society whose specialty owns the topic.

## Tier 3 — clinical reference works

Good for confirming a standard account. **Not sufficient on their own to
overturn a card** — see the rule below.

- **Medscape / eMedicine** (`medscape.com`, `emedicine.medscape.com`)
- **Merck Manual** (`merckmanuals.com`) — professional version, not consumer
- **MedlinePlus** (`medlineplus.gov`)
- **Cleveland Clinic** (`my.clevelandclinic.org`), **Mayo Clinic**
  (`mayoclinic.org`), **Johns Hopkins** (`hopkinsmedicine.org`)

⚠️ The last three are largely **patient-education** material. They are reliable
but deliberately simplified, which makes them a poor instrument for exactly the
cards this pass targets — a patient page will not adjudicate a disputed
mechanism, and its simplification may be the very thing
`known-simplifications.md` exists to flag. Use them to confirm a plain factual
claim; do not use them to settle a mechanistic dispute.

## Never fetch

- Content farms and SEO health sites, AI-generated summary sites, essay mills
- Forums, Reddit, Quora, Wikipedia (fine for orientation, never as the
  corroborating source of record)
- Any site whose authorship, date, or editorial process you cannot identify
- Anything behind a paywall you cannot actually read — do not corroborate from
  an abstract or a preview and describe it as if you read the source

## Rules for using this list

1. **Match the tier to the claim.** A mechanism gets Tier 1. A guideline
   threshold gets Tier 2. A plain factual definition can take Tier 3.
2. **A contradiction requires Tier 1 or Tier 2.** A Tier 3 page disagreeing with
   a card is *not* grounds to report a contradiction — reference works
   simplify, and the card may be more precise than the page. Escalate to a
   Tier 1/2 source or report "couldn't establish."
3. **Name the source in the summary, every time.** For each cluster, state the
   source, its tier, and what it actually said — not just "confirmed." The user
   must be able to judge the source's quality themselves, and a claim confirmed
   by a patient-education page should look different to them than one confirmed
   by a systematic review.
4. **Note the date** where the source shows one. A 2011 guideline confirming a
   2026 card is a weak confirmation, and worth flagging as such.
5. **If the topic falls outside everything here** — say so and report "couldn't
   establish." Do not go hunting on the open web because the allowlist came up
   short.

## Adding sources

Append with the domain, what it's good for, and which tier. Prefer adding a
specialty society for a field you study often over adding another general
reference work.
