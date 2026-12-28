# Applied mathematics manuscript template

Open [the worked paper](manuscript.pdf) to see how an optimisation result leads to a simulation study. Start a separate paper with starter.tex. Both documents use the same preamble and A4 layout.

## TeXstudio

1. Keep the files together. Open manuscript.tex or starter.tex as your root document.
2. Set the compiler to pdfLaTeX. For the worked paper run pdfLaTeX, BibTeX, pdfLaTeX and pdfLaTeX again. The starter initially needs only two pdfLaTeX runs.
3. For a new paper, replace the starter prompts. Add your entries to references.bib, cite them and uncomment the two bibliography lines. Run the full sequence above.

On Overleaf, select the relevant root document and pdfLaTeX. From a terminal with TeX Live or MiKTeX, use the following commands for the example.

~~~sh
pdflatex manuscript.tex
bibtex manuscript
pdflatex manuscript.tex
pdflatex manuscript.tex
~~~

## Customisation

- preamble.tex defines the page layout, colours, link style and numbered environments.
- manuscript.tex contains examples of a lemma, theorem, proofs, pseudocode, table, figure and cross-references. Its page breaks are specific to the example.
- capacity.pdf is the input figure. Replace it and update the caption when adapting this example.
- references.bib contains sample books. Check the target journal's citation style, author declarations and document class before submission.

## Reproducibility

The example uses hypothetical inputs. The companion Monte_Carlo_Capacity project generates capacity.pdf and estimates.csv with simulate.py and coverage.csv with coverage.py. The table uses the final estimates row. Sum the contains_exact column in coverage.csv to reproduce the coverage count. The paper compiles without Python. Results are static and must be updated if the experiment changes.
