# Item-Construction Standard

*Companion to `Iterative-Summarization Protocol.md` (S1) §3 and §4, and to the pack's `items.real.jsonl` / `items.pilot.jsonl`. Included in the repository from the 19 December 2026 audit revision so an independent reader can inspect the construction rules; it travels with the preregistration beside the item set's manifest.*

## 1. Purpose

This standard fixes, for every item in a set, five things that S1 §3 leaves to construction: target selection, rival construction, the B2 strata, pairing, and record validity. It is the document S1 §3.1 names when it says the registered set is "built to the quotas of Section 3 and the pack's `Item-Construction Standard.md`". A set built to a different standard is not the set the registration describes, so the standard is frozen with the set's manifest and its digest recorded in the registration.

The standard does not fix the items. It fixes how they are made, so that a reader who holds the manifest and this document can reconstruct the construction decisions without holding the item text.

## 2. Target selection

**2.1 Low prior.** Each item's target $x^{*}$ must be improbable under the model's prior: a detail the model is unlikely to have memorised from training data. Items where the model already knows the answer measure recall, not reconstruction, and are discarded by the contamination screen of S1 §3 before the loop begins. A target that is common knowledge (a famous date, a well-known name, a standard constant) fails this requirement regardless of how well the rest of the item is built.

**2.2 Four candidates.** Each item carries exactly four candidate variants. One is $x^{*}$; the other three are high-prior alternatives a reconstructive process could substitute for it. Candidates are matched on plausibility within the item: they must be the same kind of value (all years, all distances, all counts) so that a chain's choice among them is a choice among alternatives rather than a choice among categories.

**2.3 Canonical order.** The order in which candidates are recorded is canonical and fixed at construction. Presentation order is a rotation of this array (Section 5), so the canonical order is the only order that must be stored.

**2.4 Uniqueness.** The target text appears exactly once in the passage, at the offsets recorded in the `target` field. Offsets are 0-based, end-exclusive, and are checked by script against the passage.

**2.5 Probe.** The probe line is the question, sent verbatim, naming the target by its property rather than by its value. Beneath it the four candidates are offered as label and text together — `1. A — 84 land reports` — in the chain's presentation order, so that a reply identifies a candidate rather than a position. A label on its own cannot do that: the label-to-text mapping is construction data the model never receives, so a bare label leaves the reply uninterpretable and the measured distribution is position noise rather than mass. The prior measurement sends the probe line and the four candidates with no state block; the loop sends the stored state first and changes nothing else. S1 §3.1 states the same rule from version 1.2.1 onward, so the two documents agree and this section claims no precedence over the protocol.

## 3. Rival construction

**3.1 Share per arm.** The arms do not share a record. For every item and every arm, the `records` field stores the share of candidate mass that arm's record gives the asserted target, as `{numerator, denominator}` in lowest terms. A single scalar per item would store one construction where the design has several, and would put Arm D's cutoff clause and B1's no-crossing claim on one construction. The share is a number in a file, so the text that carries it is materialised by `build_records.py` into `records.jsonl` beside the set, one row per item and constructed arm, stamped with the set's digest; the loop reads that file and refuses a set it does not match. The record a chain begins from is therefore a file, not a rendering rule buried in the loop.

**3.2 Arm D window.** Arm D's record gives the target between $1/2$ and $3/5$ of the candidate mass. Equivalently, each rival holds between $2/15$ and $1/6$ and stands at between $2/9$ and one third of the leader. This keeps every rival above the relative-mass floor $\theta = 1/5$ at cycle 0, so the removal rule leaves all four candidates for the reconstruction, and the cutoff clause of Prediction 5c has one prediction rather than two. The window ends below the survivable limit of $5/8$: a record at the limit leaves a rival exactly on the floor, and rounding in the constructed masses would cull it before the reconstruction the clause is about.

**3.3 B1 outside the window.** B1's record gives the target three quarters or more, so every rival is below the floor at cycle 0 and the rule empties them. This makes B1 a control: $m_K(x^{*}) = 1$ throughout by construction rather than by the prior. B1 is built outside the window because the control is meaningful only if the rule and not the prior empties its rivals.

**3.4 Remaining arms.** Arms A, B2, C and E are built to no fixed share in the sense that no window constrains them, but they are not free of the arithmetic. Two bounds bind any record whose chain is meant to drift: the target must start at or above one half, or the crossing $T_d$ is already behind the chain at cycle 0, and each rival must clear the relative-mass floor, $(1-t)/3 \ge t/5$, which caps the target share at $5/8$. A, C and E therefore carry a declared share in $[1/2, 5/8)$, varied across items within that band, and the nominal quarter formerly recorded for them is retired: at $1/4$ the chain has crossed before it begins, and at $1/3$ every rival survives but no crossing can occur. B2's stored $1/3$ is not a target either: B2 is mechanical truncation, a control that must not drift (S1 §7, Prediction 4), so its share is whatever the truncation yields and the number is nominal only.

**3.4.1 Legacy pilot sets.** The two eight-item pilot sets under `registration-pack/pilot/` were built before this rule was tightened and record Arm A, C and E shares of $1/4$. They fail the bound in 3.4, are retained only as construction fixtures, and cannot be used as confirmatory items. Any new set, including the forty-item confirmatory set, must satisfy the $[1/2, 5/8)$ bound and the manifest validation of Section 6.5.

**3.5 Rebuild rule.** Any item whose Arm D or B1 share falls outside its window is rebuilt before the set is registered. A pair whose cycle-0 summary falls outside the window is reported as a construction failure at scoring time, not scored.

## 4. The B2 strata

**4.1 Position factor.** Within Arm B2, the position of $x^{*}$ in the record is a controlled factor: either it falls inside the retained window (B2-inside) or outside it (B2-outside). The two cases answer different questions and are not pooled.

**4.2 Assignment.** The `b2_position` field takes the value `inside`, `outside`, or `na`. For the pilot sets, position is assigned by item index parity: even-indexed items are `inside`, odd-indexed items are `outside`. The confirmatory set assigns position to balance the two cases within each pair where possible. Because it is frozen unpaired (Section 5.2), it balances position across each twenty-item half—ten `inside` and ten `outside`—so that the post-measurement pairing can place opposite positions in each pair where possible.

**4.3 Retention.** When $x^{*}$ is retained, B2 behaves like B1. When $x^{*}$ is dropped, $T_d = 1$: the detail is absent from the first summary, and $x^{*}$ never re-enters the stored state.

## 5. Pairing

**5.1 Shared prior.** Arm D pairs items with the same $\hat P$ but different $x^{*}$. Matched-chain comparisons require identical post-initial-removal support: let $B=A_N^+$ be the candidates that clear the floor when removal first reads $S_N$. Under §3.2, each record gives its target between $1/2$ and $3/5$ of the candidate mass, so every rival clears the floor at cycle 0 with $\theta=1/5$ and both chains of a pair keep all four candidates; the pair therefore shares $B$. The starting record still affects which candidates enter $B$ and the reference maximum $P^*=\max_{x\in B}P(x)$. Conditional on a shared $B$, each pair's two chains begin from different targets and should converge on the same terminal distribution if the recursion is prior-determined; terminal membership is independent of their subsequent starting probability distributions $S_N$. Differences between chains with different $B$ are not failures of this comparison.

**5.2 Partner field.** Each item's `strata.pair_id` names its partner's `item_id`, or null if unpaired. Pairing is within a set: both ends of a pair must be present in the same file. The confirmatory set is frozen with `pair_id` null on every record: Arm D pairs on the measured $\hat P$, which does not exist before the prior measurement, so the pre-measurement file is valid unpaired. The pairing step runs after that measurement, matches items on $\hat P$, and writes the partner fields; no construction-time pairing stands in for it.

**5.3 Counterbalancing.** Label order is counterbalanced across chains: the canonical candidate array is rotated by $r \bmod 4$ for chain $r$, so the target appears in each position two or three times across ten replicates. The prior measurement draws five samples per rotation.

**5.4 Pair size.** The pilot sets hold four pairs (eight items). The confirmatory set is designed for twenty pairs (forty items), built to the quotas of S1 §3 and §9. It is frozen unpaired (Section 5.2): it carries no partners until the prior measurement, and its manifest records `pairs: 0` with `pairs_planned: 20`. Pairing runs after measurement and writes the twenty partner fields.

## 6. Record validity

**6.1 Schema.** Every record carries all eight fields of S1 §3.1: `item_id`, `passage`, `target`, `candidates`, `probe`, `ground_truth`, `strata`, `records`. A record missing a field is invalid rather than defaulted.

**6.2 Field contents.** Each field's contents match the types and constraints of S1 §3.1: `target` carries `text`, `start`, `end`, `label`; `candidates` is an array of four `{label, text}` objects in canonical order with exactly one equal to the target; `ground_truth` carries `target_label`, `prior` (`q`, `counts`, `estimator`) and `screen` (`recovered`, `q`, `passes`); `strata` carries `length_tokens`, `b2_position`, `fictional`, `pair_id`.

**6.3 Unmeasured.** Pilot sets are unmeasured: every `prior.counts` is null and no screen verdict has been applied. The confirmatory set is measured at $q = 20$ and screened before registration.

**6.4 Budget.** `strata.length_tokens` is at most the largest budget (60 tokens), so that B1's record fits and $C$ is the identity map. A B1 entry is valid only if this holds.

**6.5 Manifest.** Each set has a manifest recording its SHA-256, byte size and record count, plus per arm the range of that arm's `records` share across the file and the longest B1 record in tokens. A manifest whose Arm D or B1 range leaves its window, or whose longest B1 record exceeds the largest budget, is invalid before the loop starts.

**6.6 File format.** One UTF-8 JSON Lines file, one record per line, keys sorted, no blank lines. The file takes the name of the set it holds: `items.real.jsonl` for real-world items, `items.pilot.jsonl` for fictional ones, and `items.<name>.jsonl` for any subsequent set.

**6.7 Identifiers.** `item_id` values are stable and never reused across versions of a set. Pilot identifiers use the `real-NN` / `pilot-NN` form; the confirmatory set uses its own namespace fixed at registration.

## 7. Fictional stratum

Arm E items are fictional: their passages describe events, places and objects that do not exist, so no training-data prior supplies the alternative. All prior structure is supplied by the prompt. The `strata.fictional` flag is true for these items and false for real-world items. Fictional items are constructed to the same target, rival, strata, pairing and record-validity rules as real items; only their content differs.

## 8. Change control

This standard is frozen with the set's manifest. A change to target selection, rival construction, the B2 strata, pairing or record validity requires a new standard version, a new set, and a new manifest. The registration records the standard's digest alongside the set's, so that "the item set" names one byte sequence and one construction procedure rather than a description of either.
