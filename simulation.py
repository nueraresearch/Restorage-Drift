"""Section 5's instantiation as a parameter sweep.

`--regression` holds the two settings of Figure 2 to the landmarks its caption already
states, so a change to the recursion here cannot silently disagree with the published
figure. `--sweep` runs the relative-mass floor of Section 5.2 over theta, alpha and beta
and prints T_A, T_d, T_o, the plurality interval and the terminal support as Markdown.
`--check` asserts the two invariants the table is meant to show: T_d <= T_A wherever both
are observed, and a zero plurality interval whenever only two candidates survive.

The recursion is Section 5 as written: removal reads S_n at the start of cycle n, and the
survivors are renormalized by S_{n+1} proportional to S_n^alpha P^beta on the active set.
Evidence decay is inactive in the sweep, so availability is lost through removal alone and
T_A is a property of the floor rather than of any epsilon crossing.
"""

import argparse
import sys

PRIOR = (0.25, 0.30, 0.25, 0.20)
RECORD = (0.60, 0.16, 0.14, 0.10)
FIG2_PRIOR = (0.10, 0.35, 0.35, 0.20)
FIG2_STATE = (0.94, 0.02, 0.02, 0.02)

THETAS = (1 / 5, 1 / 4, 1 / 3)
ALPHAS = (0.5, 0.8, 0.9)
BETAS = (0.3, 1.0, 1.5, 2.0)
FRACTIONS = {1 / 5: "1/5", 1 / 4: "1/4", 1 / 3: "1/3"}


def run(prior, state, alpha, beta, theta, cycles=40, x=0):
    """One trajectory under Section 5's recursion; returns its landmarks and terminal set.

    Landmarks are evaluated at n = 0 as well, because S_0 is a state the definitions apply
    to. A landmark not reached within the horizon is None, which the table prints as an
    infinity.
    """
    n = len(prior)
    S = list(state)
    K = list(range(n))
    first = {"T_A": None, "T_d": None, "T_o": None}
    for t in range(cycles + 1):
        if first["T_A"] is None and x not in K:
            first["T_A"] = t
        if first["T_d"] is None and S[x] < 0.5:
            first["T_d"] = t
        if first["T_o"] is None and any(S[y] > S[x] for y in K if y != x):
            first["T_o"] = t
        if t == cycles:
            break
        lead = max(S[y] for y in K)
        K = [y for y in K if not S[y] < theta * lead]
        total = sum((S[y] ** alpha) * (prior[y] ** beta) for y in K)
        S = [(S[i] ** alpha) * (prior[i] ** beta) / total if i in K else 0.0
             for i in range(n)]
    return {"T_A": first["T_A"], "T_d": first["T_d"], "T_o": first["T_o"],
            "support": sorted(K), "mass": S[0]}


def run_fixed(prior, state, alpha, beta, k, cycles):
    """Figure 2's own recursion: top-k truncation, no floor and no evidence term."""
    s = list(state)
    td = to = None
    for n in range(1, cycles + 1):
        keep = sorted(range(len(s)), key=lambda i: -s[i])[:k]
        c = [s[i] if i in keep else 0.0 for i in range(len(s))]
        c = [v / sum(c) for v in c]
        q = [(c[i] ** alpha) * (prior[i] ** beta) for i in range(len(prior))]
        s = [v / sum(q) for v in q]
        if td is None and s[0] < 0.5:
            td = n
        if to is None and max(s[1:]) > s[0]:
            to = n
    return td, to, s


def regression():
    """The two settings the Figure 2 caption states, held to their own landmarks."""
    cases = ((1.5, 2, 2, "W = 15"), (0.3, 4, 5, "W = 60"))
    bad = 0
    for beta, want_td, want_to, label in cases:
        td, to, final = run_fixed(FIG2_PRIOR, FIG2_STATE, 0.80, beta, 4, 12)
        ok = (td, to) == (want_td, want_to)
        print(f"  {label}: alpha = 0.80, beta = {beta:g}, k = 4  ->  T_d = {td}, "
              f"T_o = {to}, final mass {final[0]:.3f}  {'ok' if ok else 'MISMATCH'}")
        bad += 0 if ok else 1
    if bad:
        print("regression: the recursion no longer reproduces Figure 2's landmarks")
        return 1
    print("regression: both Figure 2 settings reproduce T_d and T_o")
    return 0


def sweep(prior, state, thetas, alphas, betas, cycles):
    return [(theta, alpha, beta, run(prior, state, alpha, beta, theta, cycles))
            for theta in thetas for alpha in alphas for beta in betas]


def cell(value):
    return "$\\infty$" if value is None else str(value)


def interval(got):
    if got["T_o"] is None or got["T_d"] is None:
        return "$\\infty$"
    return str(got["T_o"] - got["T_d"])


COLUMNS = ("$\\theta$", "$\\alpha$", "$\\beta$", "$T_A$", "$T_d$", "$T_o$",
           "$T_o - T_d$", "support")


def table(rows, columns=COLUMNS):
    """A Markdown table of the sweep, in the order the rows were generated."""
    out = ["| " + " | ".join(columns) + " |",
           "| " + " | ".join(":----" if i < 3 else "----:" for i in range(len(columns))) + " |"]
    for theta, alpha, beta, got in rows:
        out.append("| " + " | ".join((
            FRACTIONS.get(round(theta, 4), f"{theta:g}"), f"{alpha:g}", f"{beta:g}",
            cell(got["T_A"]), cell(got["T_d"]), cell(got["T_o"]), interval(got),
            str(len(got["support"])))) + " |")
    return "\n".join(out)


def invariants(rows):
    """The two statements the table is meant to exhibit, held over every row."""
    problems = []
    for theta, alpha, beta, got in rows:
        where = f"theta = {FRACTIONS.get(round(theta, 4), theta)}, alpha = {alpha:g}, beta = {beta:g}"
        if got["T_A"] is not None and got["T_d"] is not None and got["T_A"] < got["T_d"]:
            problems.append(f"{where}: T_A = {got['T_A']} precedes T_d = {got['T_d']}")
        if len(got["support"]) == 2 and interval(got) not in ("0", "$\\infty$"):
            problems.append(f"{where}: two candidates survive but T_o - T_d = {interval(got)}")
    return problems


def words(text):
    return len(text.split())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--regression", action="store_true")
    ap.add_argument("--sweep", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--abridged", action="store_true")
    ap.add_argument("--words", action="store_true")
    ap.add_argument("--cycles", type=int, default=40)
    args = ap.parse_args()
    if args.regression:
        return regression()
    if not (args.sweep or args.check):
        ap.print_help()
        return 2
    rows = sweep(PRIOR, RECORD, THETAS, ALPHAS, BETAS, args.cycles)
    if args.check:
        problems = invariants(rows)
        for problem in problems:
            print("  -", problem)
        print(f"check: {len(rows)} rows, {len(problems)} violations")
        return 1 if problems else 0
    if args.abridged:
        rows = [r for r in rows if r[0] in (1 / 5, 1 / 4) and r[1] in (0.5, 0.9)
                and r[2] in (0.3, 1.0, 2.0)]
    block = table(rows)
    print(block)
    if args.words:
        print(f"\n# table words: {words(block)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
