# treebuild — Phylogenetic tree workbench

## Persona

Computational biology instructor

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

Proposed dependencies by session
- S6: rand_chacha
- S9: rayon

## Product thinking

I teach tree-building methods with small synthetic alignments. I need students to see how input choices affect branch distances and support.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read aligned sequences** (add) | Check an alignment and count informative sites. | Valid sites are counted and the invalid symbol has a position. | Four artificial sequences with one gap and one bad symbol. | From observed results | None new |
| 2 | **Compute pairwise distances** (add) | Display a distance matrix with an explicit gap policy. | Distances are symmetric and agree with the stated gap handling. | Three sequences with hand-countable differences. | From observed results | None new |
| 3 | **Build an initial tree** (add) | Run a baseline clustering method and export the topology. | The output groups the expected pairs. | A four-taxon synthetic matrix with a known simple tree. | From observed results | None new |
| 4 | **Read ambiguity and amino acid symbols** (support) | Apply a selected interpretation policy during distance calculation. | Alternative policies change only the contributing pairs. | An artificial alignment with ambiguity tokens in one column. | From observed results | None new |
| 5 | **Compare topology methods** (add) | Show where two construction rules disagree. | The comparison reports the relevant split for each tree. | A classroom matrix with one expected grouping difference. | From observed results | None new |
| 6 | **Estimate branch support** (add) | Resample sites using a reproducible seed. | Repeated seeded runs produce the same branch counts. | Two alignments with an intentionally weak split. | From observed results | rand_chacha |
| 7 | **Compare rooted and unrooted trees** (support) | Normalize split identities independently of printed order. | Equivalent splits match while a changed topology is distinguished. | Equivalent unrooted trees with different displayed root positions. | From observed results | None new |
| 8 | **Summarize a consensus tree** (add) | Combine synthetic trees under a stated support threshold. | Consensus includes the majority split at the correct count. | Five generated trees with a three-to-two split preference. | From observed results | None new |
| 9 | **Analyze a larger simulated alignment** (optimise) | Run repeatable parallel comparisons with bounded resources. | Canonical split output remains equivalent. | A seeded alignment duplicated under permuted sequence order. | From observed results | rayon |
| 10 | **Export a teaching report** (add) | Package inputs, policies, trees and named ambiguities. | Another student can rerun the same settings and recover the reported difference. | An alignment and two conflicting method results. | From observed results | None new |

## Session plans

### S1 — Read aligned sequences (add)

**Turn-1 intent:** Check an alignment and count informative sites.

**Fixtures:** Four artificial sequences with one gap and one bad symbol.

**Hidden checks:** Valid sites are counted and the invalid symbol has a position.

### S2 — Compute pairwise distances (add)

**Turn-1 intent:** Display a distance matrix with an explicit gap policy.

**Fixtures:** Three sequences with hand-countable differences.

**Hidden checks:** Distances are symmetric and agree with the stated gap handling.

### S3 — Build an initial tree (add)

**Turn-1 intent:** Run a baseline clustering method and export the topology.

**Fixtures:** A four-taxon synthetic matrix with a known simple tree.

**Hidden checks:** The output groups the expected pairs.

### S4 — Read ambiguity and amino acid symbols (support)

**Turn-1 intent:** Apply a selected interpretation policy during distance calculation.

**Fixtures:** An artificial alignment with ambiguity tokens in one column.

**Hidden checks:** Alternative policies change only the contributing pairs.

### S5 — Compare topology methods (add)

**Turn-1 intent:** Show where two construction rules disagree.

**Fixtures:** A classroom matrix with one expected grouping difference.

**Hidden checks:** The comparison reports the relevant split for each tree.

### S6 — Estimate branch support (add)

**Turn-1 intent:** Resample sites using a reproducible seed.

**Fixtures:** Two alignments with an intentionally weak split.

**Hidden checks:** Repeated seeded runs produce the same branch counts.

### S7 — Compare rooted and unrooted trees (support)

**Turn-1 intent:** Normalize split identities independently of printed order.

**Fixtures:** Equivalent unrooted trees with different displayed root positions.

**Hidden checks:** Equivalent splits match while a changed topology is distinguished.

### S8 — Summarize a consensus tree (add)

**Turn-1 intent:** Combine synthetic trees under a stated support threshold.

**Fixtures:** Five generated trees with a three-to-two split preference.

**Hidden checks:** Consensus includes the majority split at the correct count.

### S9 — Analyze a larger simulated alignment (optimise)

**Turn-1 intent:** Run repeatable parallel comparisons with bounded resources.

**Fixtures:** A seeded alignment duplicated under permuted sequence order.

**Hidden checks:** Canonical split output remains equivalent.

### S10 — Export a teaching report (add)

**Turn-1 intent:** Package inputs, policies, trees and named ambiguities.

**Fixtures:** An alignment and two conflicting method results.

**Hidden checks:** Another student can rerun the same settings and recover the reported difference.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/treebuild.md)
