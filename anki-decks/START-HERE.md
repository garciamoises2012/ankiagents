# How this thing works — the plain version

This is the page for *you*, not the agents. Everything else in this folder is
written for them. You should not have to read any of it.

---

## What you do

1. Point it at a lecture, article, PDF, or PowerPoint. Say what you want cards on.
2. It builds the deck and writes `.txt` files into `anki-decks/`.
3. You import them into Anki.
4. **You do one 5-second check** (below). That's your whole job.

## The one check that matters

**After importing, open a single card and look for the "Why."**

Every card is supposed to have the answer *and* a short reason underneath it.
If the Why is there, everything worked. If it's missing, something ate it — tell
me and I'll go find it.

That's it. That single look catches the worst failure this system can have.

### If you want the earlier warning (optional)

On Anki's import screen, before you click Import:

- The top shows your columns as numbered boxes: **1, 2, 3**
- The bottom, under **Field mapping**, lists: **Front, Back, Tags**

**Count them. They should match — three boxes, three entries.** If there are
four boxes but only three entries, one column has nowhere to go, and Anki throws
it away without saying anything. Cancel and tell me.

### If you're re-importing a deck you already have

The summary afterwards should say **updated**, not **added**. If it says a pile
were *added*, you're getting duplicates sitting next to your old cards instead of
replacing them. Tell me and I'll clean it up.

---

## What the system promises

- **Every card has a reason, not just an answer.** This is the whole point. Bare
  facts are what you asked it to never produce.
- **One idea per card**, except for genuine comparison tables and "two separate
  mechanisms cause the same thing" cards, which are allowed to hold more.
- **It won't overstate.** If your source hedged, the card hedges.
- **It tells you, on the card, when it made something up from general
  knowledge.** Read the "Why" line's label:

  | What you see | What it means |
  |---|---|
  | *Why:* | Came from your own material. |
  | *Why (Author, year):* | Came from a real source it checked. |
  | *Why (not from your source — verify):* | **Filled in from general knowledge.** |
  | *Why (simplified — competing explanations exist):* | Real, but the full story is messier or disputed. |
  | *Why (source hedges — …):* | Your own source wasn't certain either. |

  The bottom three are the cards to be careful with — especially on material
  that's new to you, where you can't catch an error yourself. They're labeled on
  the card *because* you shouldn't have to remember to go looking for them. This
  replaced an older design that put the warning in an Anki tag, which you never
  see while reviewing, so in practice it warned nobody.
- **It won't invent citations.** If it names a study, that study said that thing.
- **No colored body text.** Black on bright table cells only; everything else
  inherits your theme so it stays readable in dark mode and on AnkiWeb.

## It goes online now — worth knowing

When it makes a deck, it now **looks up the shakiest claims on the web
automatically** before handing you the file. Specifically: the cards that got
one of the cautionary labels above, grouped by topic so it's a handful of
lookups, not one per card.

- **Confirmed** → the label gets upgraded and the card is trusted.
- **Couldn't find anything** → nothing changes. A failed check is not a pass.
- **The source disagrees with the card** → **it stops and asks you.** It will
  show you the card and what the source said, and it will not change anything
  until you say so. It is not allowed to quietly rewrite a card you've already
  studied because one web page disagreed.

This is on by default because a safety check you have to remember to ask for is
one you'll ask for on the decks you already feel confident about, and never on
the ones where you're lost.

**It looks for the consensus, not the latest paper.** By default it checks
against guidelines and clinical reference works — the standard account, roughly
the depth you're tested at. It deliberately will *not* let one or two case
reports rewrite a card, because a rare finding is not the standard answer.

If you want the research frontier instead — a genuinely disputed mechanism, or
material past standard review depth — **say "use frontier mode."** It'll go to
the primary literature instead. It tells you which mode it used every time.

One case where this matters: on a deck about a rare or brand-new topic, the
default mode will mostly come back "couldn't establish," because there isn't a
settled account to check against yet. That's the honest answer, not a failure —
and it'll tell you when frontier mode is the better bet for that deck.

It costs tokens — figure roughly double per deck. **Say "skip corroboration"**
for any deck where you don't want it, and it'll say in the summary that it was
skipped, so you never have to wonder whether it ran.

## Screenshots work as a source

If your material won't let you copy text — a courseware platform, a locked PDF,
a physical textbook — **just screenshot it.** Snip the page, save the image, and
point the agent at it. It reads pictures directly. Same for a phone photo of a
textbook page or a whiteboard.

**The one thing to check yourself: the numbers.** Reading text off a picture is
less reliable than reading a file, and the mistakes are quiet ones — a `1` that
was really a `7`, a decimal point that got lost, `mcg` read as `mg`. It will
**list every number it pulled from an image** in its summary, whether or not it
was sure about them. Glance down that list against your original. It takes
seconds and it's the only place this failure can be caught.

If part of your screenshot is blurry or cut off, it'll ask you to re-snip rather
than guess. Let it.

**One caution:** if the material is from a paid question bank or subscription
review platform, keep those decks to yourself. Studying from them is normal;
sharing a deck built from them isn't.

## What it will never do

- **It will never find or make an image for image-occlusion cards.** It can tell
  you which diagram is worth masking and which parts to mask, but you supply the
  picture. An AI-drawn anatomy diagram is confidently wrong in ways you'd study
  without noticing.
- **It can't see your Anki collection.** It writes files; it cannot look at what
  actually landed. That's why the check above is yours.

---

## Why there are two rulebooks

One agent writes the cards. A different one audits them, with its own separate
rulebook. Two independent checkers, so one mistake doesn't sail through.

They kept catching each other today, so it's working.

The one thing that broke: they *each* used to keep their own copy of basic facts
— like how many columns a file should have. Those copies drifted apart and
started contradicting each other, and the disagreement silently deleted the "Why"
from 42 cards. Fixed on 2026-07-18: shared facts now live in one file both read
(`format-spec.md`), while their judgment stays separate. Two nurses, one chart.

---

## If a card feels thin

**Say so.** Don't assume it's a limitation of the approach.

For weeks, cards were arriving with the answer but no reason, and that looked
exactly like "the AI couldn't go deeper." It wasn't. The reasoning was being
written and then thrown away at import by a formatting bug. The observation was
right; the explanation was wrong.

You are the only one who sees the cards in their final state. When something
feels off, that's evidence — make me go look at the actual cards in Anki, not at
the files. Seven rounds of reviewing files found nothing. One afternoon of
opening Anki found three real bugs.

---

## The other files here (you don't need to read these)

| File | What it is |
|---|---|
| `format-spec.md` | Column counts and where the rationale goes — shared truth for both agents |
| `deck-paths.md` | The real names of your decks, so nothing gets imported to a near-miss name |
| `tag-scheme.md` | Tag naming, kept consistent across decks made months apart |
| `known-simplifications.md` | Topics where the textbook story is oversimplified; cards on these get flagged automatically |
| `trusted-sources.md` | The only sites the corroboration pass is allowed to check against. Edit if you want different ones. |
| `extract_source.py` | Converts PowerPoint/PDF/Word into text the agent can read |
| `*.prev.txt` | Backups of previous deck versions, used to catch duplicates on re-import |
