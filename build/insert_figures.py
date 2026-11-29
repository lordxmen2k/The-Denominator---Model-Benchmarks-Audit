#!/usr/bin/env python3
"""
Insert the book's figure environments into the chapter sources.

Each figure is placed immediately before the anchor named for it. The
script is idempotent: a chapter that already carries the figure's label
is skipped, so it can be re-run after a chapter is edited.

Usage: python3 build/insert_figures.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CH = ROOT / "source" / "chapters"

FIGURES = [
    ("ch02.tex", "\\section{Generalising to three types of error}", "syndrome",
     "fig_syndrome", "0.95\\textwidth",
     "The three-qubit repetition code. The two parity checks $Z_{1}Z_{2}$ "
     "and $Z_{2}Z_{3}$ are measured rather than the qubits, so the encoded "
     "state survives the measurement, and the pair of outcomes names the "
     "error without naming the state."),
    ("ch03.tex", "\\section{What distance costs, and why it is not linear}",
     "distance", "fig_distance", "0.86\\textwidth",
     "The distance is the length of the shortest error chain that the "
     "stabilisers cannot detect. On a patch of lattice, a chain of $d$ "
     "errors runs from one boundary to the other, and no shorter chain "
     "produces the same syndrome as any other."),
    ("ch11.tex", "\\section{The press comparison, and what it should have been}",
     "ledger", "fig_ledger", "\\textwidth",
     "The two 2026 records as a ledger. The upper three rows are what the "
     "announcements report; the fourth is what the same two papers' "
     "numbers imply for a $10^{-21}$ per-operation budget. The gap "
     "between the two blocks is the subject of Part~III."),
    ("ch12.tex", "\\section{What happens at the distances that matter}",
     "cost", "fig_cost", "\\textwidth",
     "The denominator, as a function of distance. Both laws are exact: "
     "$2d^{2}-1$ physical qubits per logical qubit for the surface code "
     "and $(3d^{2}-1)/2$ for the colour code with SWAP-superdense "
     "syndrome extraction. The marked points are the published record at "
     "$d=7$ and the distances the two budgets of Chapter~15 demand."),
    ("ch14.tex", "\\section{From a per-round error to a per-operation error}",
     "budget", "fig_budget", "\\textwidth",
     "The distance an error budget demands, on both routes, from the two "
     "papers' own fitted suppression factors. Both curves are steep on a "
     "log--log plot, which is the point: a factor of ten in the budget "
     "costs roughly a factor of four in distance, and hence roughly "
     "sixteen in physical qubits."),
    ("ch15.tex", "\\section{The comparison, which is the point}", "compare",
     "fig_compare", "\\textwidth",
     "The two records on one axis. The open circles are the three "
     "measured points of the Quantinuum experiment; both curves are the "
     "papers' own fitted laws, extended past the measured range. The "
     "separation between the two curves is what this chapter converts "
     "into a price."),
    ("ch18.tex", "\\section{What a roadmap should say}", "roadmap",
     "fig_roadmap", "\\textwidth",
     "Physical qubits per logical qubit, implied by the published "
     "roadmaps. The vertical lines mark the published record at distance "
     "seven for the two codes of this book. IBM's Blue Jay figure is "
     "computed from IBM's own published physical-qubit count; the QuEra "
     "figures are from the company's own roadmap and are used only as "
     "evidence of what a roadmap states."),
    ("ch20.tex", "\\section{Who is in which stage}", "stages", "fig_stages",
     "\\textwidth",
     "DARPA's three stages as of 8 October 2026, with the performers in "
     "each. Stage C is a test of whether a design can be constructed as "
     "intended; it is not a ranking of current logical error rates."),
    ("ch25.tex", "\\section{Where the decoders are going}", "decoder",
     "fig_decoder", "\\textwidth",
     "The classical cost of decoding against the quantum cost of the "
     "code, from the published detector and data-qubit counts at "
     "distances 3 and 11. The fitted exponents are $3.08$ and $2.00$: "
     "the classical work grows faster than the physical qubits."),
]


def main():
    for fn, anchor, key, stem, width, caption in FIGURES:
        p = CH / fn
        s = p.read_text(encoding="utf-8")
        label = "\\label{fig:%s}" % key
        if label in s:
            print("%-12s already present" % fn)
            continue
        if anchor not in s:
            print("%-12s ANCHOR NOT FOUND: %s" % (fn, anchor))
            continue
        block = (
            "\\begin{figure}[htbp]\n"
            "\\centering\n"
            "\\includegraphics[width=%s]{../figures/%s.pdf}\n"
            "\\caption{%s}\n"
            "%s\n"
            "\\end{figure}\n\n" % (width, stem, caption, label)
        )
        s = s.replace(anchor, block + anchor, 1)
        p.write_text(s, encoding="utf-8")
        print("%-12s inserted fig:%s" % (fn, key))


if __name__ == "__main__":
    main()
