# Translating Quillmoor Cases (brief for translators)

Quillmoor Cases is a cosy pixel-art detective game for iPhone. The player is the night porter at the Inkhorn Inn in the
foggy, lantern-lit town of Quillmoor. Every case is a small theft or mix-up (a pocket watch, a pie, a pumpkin). Nobody
is ever in real trouble, and every confession ends with a smile. All ages. The tone is warm, dry and witty, a little
old-fashioned (think a gentle 1900s small town), never grim, never slangy, never childish.

## What to produce

Source: `lang/_kalla/*.json` (19 files). Each file is a list of rows:

```json
{ "id": "1k2j3h", "en": "English text", "sv": "Swedish text (only in some files)", "max": 170, "ctx": "where it is shown" }
```

For every source file write `lang/<code>/<same file name>` as ONE flat JSON object, id → translation:

```json
{ "1k2j3h": "…", "9x8y7z": "…" }
```

Also write `app/appstore-<code>.md` (see the end).

## Rules

1. **Every id must be present.** Translate from the English; the Swedish (when given) is a second reference for meaning.
2. **Placeholders** `{0}`, `{1}`, `{2}` must appear in the translation exactly as often as in the English. They are
   replaced by first names, numbers, prices or (when the context says so) a place phrase. Put them where your grammar
   wants them. When `{0}` is a name, phrase the sentence so the name can stay uninflected (nominative) where possible.
3. **`max` is the longest allowed length in characters.** Text is drawn in a small pixel font in fixed boxes; longer text
   is cut off. If a faithful translation is too long, shorten it and keep the clue or the joke. Labels with max 24–30
   (names of clues, things, buttons) are the tightest: prefer a short natural word.
4. **Keep the facts exact.** Cases are logic puzzles. Do not change who has big or small boots, who is left- or
   right-handed, tall or short, hair colours, habits (tea, pipe, peppermints), times of day, numbers, colours, or which
   object was where. Translate these the same way every time (see the glossary you write first).
5. **Names of people stay as they are**: Ada Brasswick, Bertil, Corvin, Dolly, Edmund, Fenna, Gus, Hattie, Ivo, Juno,
   Rook, Sable, Marlow, Nell, Percy, Tilda Wick, Oskar Ferrule, Mirabel Fig, Bram Kettle, Blot (the black inn cat),
   the Mayor. "Quillmoor" and "Quillmoor Cases" stay. "8bitcat", "Game Center", "App Store", "TestFlight" stay.
   Place names may be translated naturally (the Inkhorn Inn, Lantern Quarter, the Harbor, the Market, Castle Hill,
   Lantern Lane) but must then be the same everywhere.
6. **Characters.** Use only letters of your language's normal alphabet plus these punctuation marks:
   `. , ! ? : ; ' ’ ‘ " “ ” „ ‚ « » ‹ › - – — ( ) / + = % & # * … · ° [ ] @ $ € £ ¡ ¿` and the symbols `★ ♥ ♪ → ✓ ✗ ●`.
   No emoji, no non-breaking spaces, no other symbols. Keep `\n` line breaks where the English has them. Use your
   language's own quotation marks from the list above.
7. Speak to the player informally (du / tu / tú / jij / sinä / ty / sen / kamu) unless a character would clearly be
   formal in your language; townsfolk may address the porter politely if that is natural.
8. Measures: the English uses pounds, ounces and stone in a few Market cases. Convert to natural units for your
   language (kilos, grams) and keep the numbers consistent inside a case.
9. Terms used everywhere, translate once and keep: magnifier / magnifying glass (the hint currency, short word),
   case, case file, clue, suspect, culprit, notebook, board (cork board with threads: gold thread fits, red thread is a
   contradiction), accuse, daily case, streak, rank (Apprentice … Master Detective), trophy, curio, collection, coat,
   Detective License, Starter Kit, the Market Fair, townsfolk, night porter.

## Order of work

1. Read this brief and `lang/_kalla/ui-1.json` … `ui-3.json` first. Write `lang/<code>/_ordlista.md`: your glossary
   (the terms in rule 9, the place names, the traits: big/small boots, left-/right-handed, tall/short, hair colours,
   tea/pipe/peppermints, and the trace substances such as clock oil, fish scales, tar, flour, soot).
2. Translate the files one at a time and write each one with the Write tool as soon as it is done:
   `ui-1..3`, `dag-1..4` (templates of the generated daily case), `lantern-1..3`, `harbor-1..4`, `market-1..4`, `butik`.
3. `butik.json` holds App Store and Game Center texts and push notifications. Its limits are **hard limits** set by
   Apple (names 30, purchase descriptions 45, event texts 30/50/120).
4. Write `app/appstore-<code>.md` by translating `app/appstore-en.md`: the blocks **Name** (keep "Quillmoor Cases"),
   **Subtitle** (max 30 characters), **Promotional Text** (max 170), **Description** (max 4000), **What's New** and
   **Keywords** (max 100 characters in total, comma-separated without spaces after commas, words players of your
   language would search for; do not repeat words from the name or subtitle). Keep the same Markdown layout: a bold
   heading line followed by a fenced code block. Leave out Support URL, Marketing URL, Copyright and Notes.
5. Check yourself: run `node tools/sprak.mjs koll <code> --langa` from the project root. It must print 0 errors
   (missing rows, placeholder mismatches, characters the font lacks, store texts over their hard limit). Lines marked
   `~` are too long for their box: shorten them until none are left, or at most a handful that exceed by a few characters.
6. Report: the number of rows, anything you were unsure about, and the terms you chose for the glossary.

Do not edit any other file. Do not commit.
