# House style

Every write-up in this repository follows the same rules, so that a reader who is not an expert can follow it.

## Typesetting

- **One typeface:** Newsreader, in black on white.
- **Three kinds of emphasis only:** size for headings, *italics* for names of steps and asides, and **bold** for the key statements.
- No colors, boxes, rules or code fonts. Math is typeset with KaTeX.
- To build the PDF of any write-up, run `python tools/render.py path/to/FILE.md`, which writes `FILE.pdf` next to it. `python tools/render.py --all` rebuilds everything. It needs Edge or Chrome.

## Writing

1. **Open with the answer.** Start with a title that says what is true, a one-line source citation in italics, and then **In one sentence.**
2. **State the question as the poser would**, defining every symbol before using it.
3. **Give the idea before the proof**: a short paragraph that a reader could remember after a single read.
4. **Prove in short, named steps.** One claim per step, and say *why* before *how*.
5. **Be honest about scope.** Say what is not proved, what was known before, and that the work has not been refereed.
6. **Credit AI help** in a closing italic line.
