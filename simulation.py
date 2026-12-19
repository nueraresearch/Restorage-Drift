"""Section 5's instantiation as a parameter sweep.

`--regression` holds the two settings of Figure 2 to the landmarks its caption already
states, so a change to the recursion here cannot silently disagree with the published
figure. `--sweep` runs the relative-mass floor of Section 5.2 over theta, alpha and beta
and prints T_A, T_d, T_o, the plurality interval and the support at T_d as Markdown.
`--check` asserts the two invariants the table is meant to show: T_d <= T_A wherever both
are observed, and a zero plurality interval whenever only two candidates survive at T_d,
which is where the interval starts.

The recursion is Section 5 as written: removal reads S_n at the start of cycle n, and the
survivors are renormalized by S_{n+1} proportional to S_n^alpha P^beta on the active set.
Evidence decay is inactive in the sweep, so availability is lost through removal alone and
T_A is a property of the floor rather than of any epsilon crossing.
"""

import argparse
import math
import sys

PRIOR = (0.25, 0.30, 0.25, 0.20)
RECORD = (0.60, 0.16, 0.14, 0.10)
FIG2_PRIOR = (0.10, 0.35, 0.35, 0.20)
FIG2_STATE = (0.94, 0.02, 0.02, 0.02)

THETAS = (1 / 5, 1 / 4, 1 / 3)
ALPHAS = (0.5, 0.8, 0.9)
BETAS = (0.3, 1.0, 1.5, 2.0)
FRACTIONS = {1 / 5: "1/5", 1 / 4: "1/4", 1 / 3: "1/3"}

# The rows 1.2.0 prints: two floors that keep more than one rival alive, two alphas
# either side of the interesting range, and three betas that span weak to strong prior.
ABRIDGED_THETAS = (1 / 5, 1 / 4)
ABRIDGED_ALPHAS = (0.5, 0.9)
ABRIDGED_BETAS = (0.3, 1.0, 2.0)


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
    support_at_td = None
    for t in range(cycles + 1):
        if first["T_A"] is None and x not in K:
            first["T_A"] = t
        if first["T_d"] is None and S[x] < 0.5:
            first["T_d"] = t
            support_at_td = tuple(K)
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
            "support": sorted(K), "support_at_Td": support_at_td, "mass": S[0]}


def closed_form_T_A(prior, record, theta, alpha, beta):
    """The target's removal cycle from the ratio contraction, or None if the form does not apply.

    The form is restricted to the case where the target leads at cycle 0 and m is the rival
    with the largest prior among the rivals that clear the initial floor theta * record[0].
    Choosing m across the whole universe is wrong: a higher-prior rival below the floor is
    removed at cycle 0 and never sets the floor. The record must lead at cycle 0, and m must
    still lead at every cycle up to the one that removes the target; only then does the
    log-ratio to m contract to rho = (beta/(1-alpha)) log(P_x/P_m) while the floor is set by
    m. Ask closed_form_applies() before quoting a number from here. None can mean that the
    conditions fail, that the target does not lead at cycle 0, or that it is never removed.
    """
    if record[0] <= 0 or any(v < 0 for v in record):
        return None
    if record[0] < max(record):
        return None
    floor = theta * record[0]
    survivors = [i for i in range(1, len(prior))
                 if record[i] > 0 and record[i] >= floor]
    if not survivors:
        return None
    m = max(survivors, key=lambda i: (prior[i], -i))
    r0 = record[0] / record[m]
    rstar = (prior[0] / prior[m]) ** (beta / (1 - alpha))
    if rstar >= theta:
        return None
    n = math.log((math.log(theta) - math.log(rstar)) /
                 (math.log(r0) - math.log(rstar))) / math.log(alpha)
    return math.floor(n) + 2


def _replay(prior, record, theta, alpha, beta, cycles):
    """The removal loop with the leader of each cycle kept, for the closed form's conditions."""
    n = len(prior)
    k = list(range(n))
    s = [max(0.0, float(v)) for v in record]
    out = []
    for _ in range(cycles):
        total = sum(s[i] for i in k)
        if total <= 0:
            break
        s = [s[i] / total if i in k else 0.0 for i in range(n)]
        leader = max(k, key=lambda i: s[i])
        out.append((list(k), leader))
        floor = theta * s[leader]
        k = [i for i in k if not s[i] < floor]
        if not k:
            break
        tot = sum((s[i] ** alpha) * (prior[i] ** beta) for i in k)
        s = [(s[i] ** alpha) * (prior[i] ** beta) / tot if i in k else 0.0 for i in range(n)]
    return out


def closed_form_applies(prior, record, theta, alpha, beta, cycles=60):
    """Whether the conditions closed_form_T_A needs actually hold for this draw.

    The form tracks the log-ratio to m, the strongest-prior rival above the initial floor,
    while the removal rule compares every candidate with the leader at that cycle. The two
    agree only if the record leads at cycle 0 and m still leads at every cycle through the
    one that removes the target; otherwise the floor is set by a candidate the form is not
    tracking, and quoting the form gives a cycle that is not the one the rule produces.
    """
    n = len(prior)
    if record[0] <= 0 or any(v < 0 for v in record):
        return False
    trace = _replay(prior, record, theta, alpha, beta, cycles)
    if not trace:
        return False
    target = closed_form_T_A(prior, record, theta, alpha, beta)
    if target is None:
        return False
    floor = theta * record[0]
    rivals = [i for i in range(1, n) if record[i] >= floor and record[i] > 0]
    if not rivals:
        return False
    m = max(rivals, key=lambda i: (prior[i], -i))
    return _leaders_hold(trace, m, target)


def _leaders_hold(trace, m, target) -> bool:
    """The record leads at cycle 0 and m leads every cycle after it, up to removal.

    The trace must cover every cycle up to the proposed removal cycle; a horizon shorter
    than target cannot confirm the condition and returns False.
    """
    if len(trace) < target:
        return False
    for cycle, (active, leader) in enumerate(trace[:target]):
        if 0 not in active:
            return False
        if leader != (0 if cycle == 0 else m):
            return False
    return True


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


def abridged(rows):
    """The rows the table prints, selected by the constants above."""
    return [r for r in rows if r[0] in ABRIDGED_THETAS and r[1] in ABRIDGED_ALPHAS
            and r[2] in ABRIDGED_BETAS]


SENSITIVITY_TARGETS = (0.50, 0.55, 0.60)


def record_at(target, record=RECORD):
    """The base record with its target set, the rivals keeping their proportions."""
    rest = 1.0 - target
    base = sum(record[1:])
    return (target,) + tuple(rest * v / base for v in record[1:])


def sensitivity(cycles):
    """The printed cells under each record target S1's window allows."""
    for target in SENSITIVITY_TARGETS:
        rows = abridged(sweep(PRIOR, record_at(target), THETAS, ALPHAS, BETAS, cycles))
        pairs = sum(1 for *_, got in rows
                    if got["support_at_Td"] is not None
                    and len(got["support_at_Td"]) == 2)
        zero = sum(1 for *_, got in rows if interval(got) == "0")
        finite = sum(1 for *_, got in rows if got["T_A"] is not None)
        print(f"### record target {target:.2f} (rivals rescaled to {1 - target:.2f})")
        print(table(rows))
        print(f"# {pairs}/12 with two at T_d, {zero}/12 with zero interval, "
              f"{finite}/12 with finite T_A\n")
    return 0


def cell(value):
    return "$\\infty$" if value is None else str(value)


def interval(got):
    if got["T_o"] is None or got["T_d"] is None:
        return "$\\infty$"
    return str(got["T_o"] - got["T_d"])


COLUMNS = ("$\\theta$", "$\\alpha$", "$\\beta$", "$T_A$", "$T_d$", "$T_o$",
           "$T_o - T_d$", "support at $T_d$")


def table(rows, columns=COLUMNS):
    """A Markdown table of the sweep, in the order the rows were generated."""
    out = ["| " + " | ".join(columns) + " |",
           "| " + " | ".join(":----" if i < 3 else "----:" for i in range(len(columns))) + " |"]
    for theta, alpha, beta, got in rows:
        # The support column is read at T_d, because that is where the interval starts
        # and the point the plurality claim is about. The terminal set says nothing
        # about the interval when a rival was removed earlier.
        alive = got["support_at_Td"]
        out.append("| " + " | ".join((
            FRACTIONS.get(round(theta, 4), f"{theta:g}"), f"{alpha:g}", f"{beta:g}",
            cell(got["T_A"]), cell(got["T_d"]), cell(got["T_o"]), interval(got),
            "—" if alive is None else str(len(alive)))) + " |")
    return "\n".join(out)


def invariants(rows):
    """The two statements the table is meant to exhibit, held over every row.

    The plurality claim is read at T_d, not at the horizon. The interval is measured from
    T_d, so the candidates that matter are the ones alive then; a terminal set of two says
    nothing if the second rival was already removed when the interval began.
    """
    problems = []
    pairs = 0
    for theta, alpha, beta, got in rows:
        where = f"theta = {FRACTIONS.get(round(theta, 4), theta)}, alpha = {alpha:g}, beta = {beta:g}"
        if got["T_A"] is not None and got["T_d"] is not None and got["T_A"] < got["T_d"]:
            problems.append(f"{where}: T_A = {got['T_A']} precedes T_d = {got['T_d']}")
        alive = got["support_at_Td"]
        if alive is not None and len(alive) == 2:
            pairs += 1
            if interval(got) not in ("0", "$\\infty$"):
                problems.append(f"{where}: two candidates survive at T_d but "
                                f"T_o - T_d = {interval(got)} (terminal support "
                                f"{len(got['support'])})")
    if pairs == 0:
        problems.append("no row reaches T_d with two candidates, so the interval claim "
                        "is not exercised")
    return problems


def words(text):
    return len(text.split())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--regression", action="store_true")
    ap.add_argument("--sweep", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--abridged", action="store_true")
    ap.add_argument("--sensitivity", action="store_true")
    ap.add_argument("--words", action="store_true")
    ap.add_argument("--cycles", type=int, default=40)
    args = ap.parse_args()
    if args.regression:
        return regression()
    if args.sensitivity:
        return sensitivity(args.cycles)
    if not (args.sweep or args.check):
        ap.print_help()
        return 2
    rows = sweep(PRIOR, RECORD, THETAS, ALPHAS, BETAS, args.cycles)
    if args.check:
        problems = invariants(rows)
        bad = []
        for theta, alpha, beta, got in rows:
            want = closed_form_T_A(PRIOR, RECORD, theta, alpha, beta)
            if want != got["T_A"]:
                bad.append((theta, alpha, beta, got["T_A"], want))
                problems.append(
                    f"theta = {FRACTIONS.get(round(theta, 4), f'{theta:g}')}, "
                    f"alpha = {alpha:g}, beta = {beta:g}: T_A = {got['T_A']}, "
                    f"the closed form gives {want}")
        for problem in problems:
            print("  -", problem)
        pairs = sum(1 for *_, got in rows
                    if got["support_at_Td"] is not None
                    and len(got["support_at_Td"]) == 2)
        print(f"check: {len(rows)} rows, {pairs} with two candidates at T_d, "
              f"{len(problems)} violations; the closed form matches T_A on "
              f"{len(rows) - len(bad)}/{len(rows)}")
        return 1 if problems else 0
    if args.abridged:
        rows = abridged(rows)
    block = table(rows)
    print(block)
    if args.words:
        print(f"\n# table words: {words(block)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
