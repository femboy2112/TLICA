# Two boundary tests for the Minerva liaison

**Research supplement · 14 December 2026.** These are independent deductions from the [public T2 observation proposal](../../docs/minerva/epistemic-status-lattice-20261126.md) and [public T4 composition proposal](../../docs/minerva/being-colouring-composition-20261126.md). Their historical text stands. The tests concern synthetic records and sets only. No private mapping or running product is assessed.

## M1 · What can a combination certify?

In T2 §§2–4, modality M is an antichain. For two different frames a common lower bound would have to equal each of them, which is impossible. Even fictional and hypothetical have no meet in M. The rule “any non-actual input makes the combination non-actual” gives a useful veto. It does not select a unique frame. The same caution applies to merging distinct speaker identities into a single identity.

Within one frame, represent warrant W by the subsets of two formal markers. The empty set stands for unverified, the two singletons for reported and inferred, and the full set for established. This represents the order only. Determinacy D is ordered ambiguous below resolved. I12 excludes the established–ambiguous pair, leaving seven grades.

**Disclosed.** Intersect the warrant sets and take the lesser determinacy. This is the greatest lower bound of any nonempty finite family of admitted grades. Indeed, if the intersection is full then every input is established and thus resolved. The product meet is therefore admitted. Any other lower bound is below it in both coordinates. In particular reported and inferred meet at unverified. Taking their union instead would manufacture establishment without a witness.

One conservative implementation of the partial operation works as follows.

1. Require present observations at the same live fence. Reject malformed grades and any established record lacking its own host witness. Treat a non-present status as evidence about availability only.
2. For a single frame, return the grade of the **existing citations** with references to all immutable input records. Preserve both relayer and attributed speaker, provenance, decision authority, confirmation, and parent marks there. Duplicating a reference adds no source. For mixed frames reject the single-frame claim. A display can keep the records in separate named groups, with no collective content grade.
3. Even if every citation is established, the bundle creates no witness for a new proposition. For a new inference use at most inferred warrant. The witness below also takes the meet with the citation grade, a conservative additional choice. Establishment requires a separate host witness and resolution. Non-actual material never backs an actual commitment.

This is [the marked carrier](CARRIER.md) applied to evidence. The Boolean veto, grade of citations, and witness of a new result answer three different questions.

## M2 · What must survive an addition for it to be undoable?

Fix T4 §§1–4 at one instant, with frozen base, fixed profiles, priorities, windows and activations for retained members. Take an approved key set F. Adding k is set union, so L3 holds. Removing k afterward gives F with k removed. This equals F exactly when **k was absent before addition**. Under that freshness condition, recomputing the expression restores it. For a duplicate addition the inverse operation is a no-op.

**Refuted without freshness.** A single pre-existing active member contributes +1 to base zero in the window [−1,1]. Adding its key again leaves expression 1. Removing it yields 0. Conversely with two such members, removing either preserves expression 1 through saturation while changing membership. A test of expression bytes alone can miss state loss.

**Disclosed sharp bound.** Let U be a known finite key universe. Allow any initial subset. Retain only the final set and a known ordered list of addition batches, whose union A has r distinct keys. Assume no side channel reveals previous membership. Exact restoration requires and suffices to retain **r additional bits** in the worst case.

For any attainable final set the initial membership outside A is fixed. The initial subset inside A can be any of the 2ʳ subsets, all giving that same final set. A decoder needs distinct codes for all of them. Save one old-membership bit per distinct touched key and replace the touched portion by those bits to attain the bound. Replaying the batch prefixes from the recovered set reconstructs every intermediate set. Repeated additions cost no extra bits under these assumptions. More generally with restricted prior families, the minimum alphabet is the largest number of permitted originals sharing one retained record. Number the originals separately within each fiber. This is the same decoding principle as [C3](CARRIER.md).

An accessible prior revision may already supply the missing bits. This calculation restores logical membership only. It neither rolls back an append-only audit trail nor restores altered activations, deletes anyone's memory or grants approval. The [T5 removal probe](../../docs/minerva/being-switching-test-map-20261127.md) can test freshness, duplicate no-op undo and full family identity independently of the expression digest.

## Finite replay

Run `make check-observer` or `python3 -I research/principia_observatoris/minerva.py`. The [witness](minerva.py) and [receipt](receipts/minerva.json) are deterministic.

- **Observed M1.** Direct lower-bound search agreed with the implementation on all 49 grade pairs. All 343 triples passed associativity. Across five frames, 245 same-frame pairs passed and 980 mixed pairs were rejected. Six non-present cases and three invalid grade, witness or fence cases were rejected.
- **Observed M2.** All 1,365 ordered pairs of addition batches on universes of size zero through five were crossed with every initial set, giving 37,449 traces. The fiber counts matched the bound. Naive removal changed the original in 33,543 traces.
- **UNVERIFIED beyond this scope.** The next discriminator is a versioned sequence that changes an activation or profile between operations. Test restoration of membership and restoration of expression separately. A changed expression with correct membership would defeat an extension of M2 to arbitrary time evolution.
