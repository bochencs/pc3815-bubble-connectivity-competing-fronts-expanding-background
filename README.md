# PC-003815 · Bubble connectivity and competing fronts on an expanding background

The [18-page paper](output/pdf/PC3815.pdf) answers a construction problem for a specified thermal model. The mathematical results in §§2–7 hold in infinite comoving space. The paired simulation in §8 measures a finite-volume statistic and does not enter any proof.

## What is proved

* At fixed finite time the primary growth model reduces to a Boolean model with time-dependent intensity and radius law, with an optional homogeneous thermal feedback closure. Two finite criteria in §3 and strict scaling allow bracketing a finite onset to arbitrary absolute accuracy under the effective input hypotheses. This is a computability theorem. Near the critical multiplier the finite integrals can be impractically large. The proof does not classify connectivity at exact criticality.
* Smooth temperature laws held fixed across two expansion histories give nonoverlapping rigorous bounds on the false fraction at onset, below 0.00000287 and above 0.00413. Four separated pulses suffice for an upper bound below 0.672. The extreme scale ratios are constructed to prove separation. No particle-physics model is fitted.
* The joint evolution of several primary and terminal products retains the random volume available for secondary nucleation. Replacing this volume by its mean can reverse a completion decision. A moving second generation at constant clock speed ratio has an exact large-time exponent and matching upper and lower orders for the first correction. The rates in that asymptotic theorem are constant in the primary clock.
* The complete specifications and boundaries of application are in §§1, 2, 5, 6 and 8.4. Physical volumes of finite regions are expectations. The model assumes common isotropic speed within each generation, homogeneous cooling and the prescribed interface rules. Microscopic fluid deflection, space-dependent reheating and arbitrarily fast secondary fronts are outside this model.

## Files

The Markdown manuscript consists of [PROOF.md](PROOF.md), [CORRECTION.md](CORRECTION.md) and [NUMERICS.md](NUMERICS.md), in that order. The three generated TeX sections and [wrapping.pdf](wrapping.pdf) accompany [PC3815.tex](PC3815.tex).

The four CSV files store one row per history. Within a given side and trial, all three rows share every draw, with only the second clock episode shifted. There are 256 trials per size, 1,024 triples and 3,072 rows. Under the ideal independent-trials model at each size, the 24 order-statistic intervals cover their respective population medians simultaneously with probability at least 96.66%. No assumption of independent histories or independent sizes enters that bound. Finite-size bias and numerical error are separate from sampling uncertainty.

## Reproduction

Use a fresh copy of the package for regeneration. Run from the directory containing this file. Python 3.12.13, python-flint 0.9.0 and a standard C++17 compiler were used locally.

~~~sh
python3 -B check.py
python3 -B summarize.py
~~~

The first program checks the analytic examples and all §4 interval endpoints with rational arithmetic and Arb at 192 bits. The second uses the Python standard library to check pairing, time monotonicity, intensity transforms, the reported medians, outward endpoints and the contributions in §8.4. Expected output is in [check.log](check.log) and [summary.log](summary.log).

~~~sh
c++ -std=c++17 -O3 -Wall -Wextra winding.cpp -o winding
mkdir -p replay
for side in 8 12 16 24
do
    ncheck=0
    if [ "$side" = 8 ]
    then
        ncheck=8
    fi
    ./winding "$side" 256 "$ncheck" > "replay/winding-$side.csv"
    cmp "winding-$side.csv" "replay/winding-$side.csv"
done
~~~

The C++ computation uses the standard 64-bit Mersenne Twister with seeds fixed by the side. Exponential interarrival times generate the two Poisson counts. The first eight matched triples at side eight have independent algorithmic checks of both sides of the wrapping time by full adjacency and breadth-first search. Preserve assertions when compiling. Two independent builds on the same machine produced byte-identical copies of all four CSV files. Differences in floating-point libraries can affect the final decimals on other systems.

To compile the included TeX directly, run twice with a full TeX Live installation.

~~~sh
pdflatex -halt-on-error PC3815.tex
pdflatex -halt-on-error PC3815.tex
~~~

To regenerate the section files and vector figure from Markdown and CSVs, use Python with reportlab 5.1.3, pypandoc_binary 1.17 and pypdf 7.4.2, and TeX Live 2026.

~~~sh
python3 -B make_paper.py
~~~

The rebuild creates temporary files in tmp/pdfs and places the finished paper in output/pdf. Regeneration overwrites the TeX files and wrapping.pdf.

## AI trajectory

- Chronological sanitized trace: [trace/session_trace.jsonl](trace/session_trace.jsonl) (70 UTC events across 3 sessions)
- Overview: [AI_TRAJECTORY.md](AI_TRAJECTORY.md)
