# 4. Plan take-off and estimating

## The problem
Estimating electrical work from a house plan means finding the electrical sheet, reading the legend, counting each symbol and pricing it. It is slow, and a small miscount can change the quote.

## What I built
A take-off tool, in plain steps:

1. Find the electrical sheets in the plan PDF.
2. Read the legend from the PDF's own text layer. If a sheet has no text layer, fall back to reading the picture.
3. Count the symbols.
4. Apply a price list for that builder.
5. Produce a **draft** estimate and a review screen for a person.

Extra checks I added:
- Measure each sheet's scale from its own dimension numbers, and compare it with the printed scale.
- Find "owner to supply" and "by owners" lines in the notes.
- Strip client details from files before they are kept. A file it cannot read counts as a failure, not a pass.
- Compare a revised plan with the first one.

## How I tested it
- **Blind legend read.** Three plan sets, 51 legend rows in all. Each was read three times at three image sizes from the picture alone. **All 9 reads matched on every row**, for name and quantity.
- **Scanned addenda.** On a 13-page scan I read 27 lines of electrical selections twice. One digit in an account number could not be read with certainty. It was marked low confidence and not guessed.

## 3D house model
I also built a realistic 3D model of a house from its plan sheets in Blender, with a 360 degree walk-through. It has 11 viewpoints rendered at 5120 x 2560 and 51 browser checks. It is a presentation tool, not a quote.

## Rule
The model reads and drafts. Prices come from a price list. Anything that is a guess is labelled a guess.
