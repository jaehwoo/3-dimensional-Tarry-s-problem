# Complete affine jets in higher dimensions

The note studies the continuous Tarry integral over the cube with the complete nonconstant coefficient space. Its sufficient degree thresholds concern the proof in this note. No optimality is asserted for those thresholds.

## Reading guide

- Pages 2–4 give the first-exit lemma, the orbit rank estimate with sharp examples, the issue of tube multiplicity and the lower bound.
- Pages 5–9 prove the large-degree estimate. Page 9 also gives a limitation of estimates through the largest unit band.
- Page 10 handles the quadratic case and lists the external references. The paper links point to the manuscript revision with the simultaneous first-exit argument.

## Reproduction

Run the following commands in the extracted directory. The script needs Python 3.9 or newer and the standard library. The document uses pdfLaTeX with Latin Modern and the packages listed in its preamble.

```sh
python3 check.py
pdflatex -no-shell-escape -halt-on-error Tarry_Higher_Dimensions.tex
pdflatex -no-shell-escape -halt-on-error Tarry_Higher_Dimensions.tex
```

The script rewrites `degrees.csv`. The file `checks.txt` contains the expected console output. All rational comparisons are exact. The column `strict_test` records only the inequality on page 1. Quadratics have their own argument.

The script checks the finite degree table, selected composition sums and vertex weights, the ranks of explicit quartic examples, and finite cases of the obstruction on page 9. The mathematical arguments for arbitrary dimensions appear in the note. The code does not verify those arguments in Lean or certify the independent all-degree result claimed in Chen's preprint.
