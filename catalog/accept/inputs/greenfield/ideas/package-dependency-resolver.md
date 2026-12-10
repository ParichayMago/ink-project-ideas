# package-dependency-resolver — Package dependency resolver

## Persona

Package maintainer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a package maintainer and need this tool for my local workflow. A language ecosystem maintainer resolves package versions, explains conflicts, and reproduces builds from lockfiles. Transitive constraints, feature choices, platform conditions, and minimal-change upgrades make solving and explanations hard.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Version selection** (add) | Pick a coherent set of packages from this small offline registry. | Verify the solver finds the valid older combination. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the chosen graph satisfies that pin, incompatible versions are excluded, and the resolver may select any valid version under its stated policy. | Build a graph where picking the newest direct dependency first fails. | See S1 | None new |
| 2 | **Platform-specific dependencies** (add) | I need a package set that makes sense on each platform I ship. | Resolve for both targets and check each includes only its own conditional dependency. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — target-specific edges appear only where allowed, its conditional edge disappears, and the original resolution returns. | Add one conditional dependency for each of two synthetic targets. | See S2 | None new |
| 3 | **Conflict explanation** (reliability) | Tell me why these two optional features can’t be installed together. | Trace the conflict to both root requests, then disable one and confirm resolution. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the report names both ranges, a solution appears, and it stays out of the original conflict explanation. | Enable features with incompatible transitive bounds. | See S3 | None new |
| 4 | **Workspace resolution** (add) | Several local packages share dependencies. Help me upgrade them together. | Inspect the chosen common version against both members’ ranges. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both requirements appear, its new constraint is traceable, and its constraint leaves the solve. | Make two workspace members depend on compatible ranges of one library. | See S4 | None new |
| 5 | **Reproducible updates** (add) | I want to upgrade one dependency without rewriting my entire lockfile. | Check pinned unaffected packages and reproducible resolution from the saved lockfile. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the proposed lock diff names it, the reason for each additional change is visible, and the original lockfile bytes remain. | Add unrelated newer releases and request a targeted update. | See S5 | None new |
| 6 | **Registry metadata indexing** (add) | Help me browse a large offline package catalog before solving anything. | Both are queryable by exact identity. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — all three metadata records exist, fresh resolution follows the withdrawal rule, and package and version counts stay stable. | Import two releases with distinct metadata. | See S6 | None new |
| 7 | **Feature unification** (add) | Help me see which optional features become active through multiple dependency paths. | The resulting feature set follows the declared policy. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both features appear active, unused implications clear, and removing only the first preserves still-requested features. | Two parents request different features. | See S7 | None new |
| 8 | **Virtual capabilities** (add) | I want dependencies to request a capability supplied by interchangeable packages. | The solver selects one compatible provider for a consumer. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both candidates are identified, the selected graph names it, and a valid alternative or clear conflict appears. | Declare two providers. | See S8 | None new |
| 9 | **Dependency policy audit** (add) | Help me review a proposed dependency update against our project policies. | Disallowed sources are identified by path. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the exception appears on that package, the exception stays scoped, and the finding reappears. | Apply a local allowlist to a fixture graph. | See S9 | None new |
| 10 | **Large-graph performance** (optimise) | I want to know why some dependency graphs take much longer to resolve. | Time and decision counts are recorded together. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — selected leaves have stable identities, the solution follows the same tie rules, and counts and timings expose the scaling change. | Solve a layered graph with a known solution. | See S10 | None new |

## Session plans

### S1 — Version selection (add)

**Turn-1 intent:** Pick a coherent set of packages from this small offline registry.

**Fixtures:** Build a graph where picking the newest direct dependency first fails.

**Hidden checks:** Verify the solver finds the valid older combination. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the chosen graph satisfies that pin, incompatible versions are excluded, and the resolver may select any valid version under its stated policy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show why this version was selected. | Trace a transitive bound back to a root dependency. |
| If the solver gives up after choosing the newest version | Revisit that choice when the second root rules it out. | Compare the result with the known compatible older assignment. |
| The chosen version has a traceable constraint | Handle a compatible version discovered after backtracking. | Add a newest version that blocks another root and compare the chosen solution. |
| Backtracking finds the compatible combination | Respect prerelease policy explicitly. | Add a prerelease fixture and inspect default and opt-in choices. |
| Prerelease policy is visible | Resolve again with shuffled registry order. | Compare the selected package/version set. |
| The turn-five check passes | Can a locked direct package constrain a transitive choice? | Pin one direct dependency. The chosen graph satisfies that pin. |
| The chosen graph satisfies that pin | Now I’d like to narrow a transitive range. | Narrow a transitive range. Incompatible versions are excluded. |
| If the turn-six result differs | Can we trace what happens when we pin one direct dependency? I expected this result — the chosen graph satisfies that pin. | Capture the failing case, then repeat it once after the change. Confirm that the chosen graph satisfies that pin. |
| Incompatible versions are excluded | Now help me remove the pin. | Remove the pin. The resolver may select any valid version under its stated policy. |
| The resolver may select any valid version under its stated policy | Can we keep the turn-three example working when we remove the pin? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Add a newest version that blocks another root and compare the chosen solution. Then use the newer fixture to remove the pin and confirm that the resolver may select any valid version under its stated policy. |
| Both the earlier workflow and the turn-eight case pass | Give me a graph showing exactly where the direct pin constrains the solve. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the chosen graph satisfies that pin, incompatible versions are excluded, and the resolver may select any valid version under its stated policy. |

### S2 — Platform-specific dependencies (add)

**Turn-1 intent:** I need a package set that makes sense on each platform I ship.

**Fixtures:** Add one conditional dependency for each of two synthetic targets.

**Hidden checks:** Resolve for both targets and check each includes only its own conditional dependency. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — target-specific edges appear only where allowed, its conditional edge disappears, and the original resolution returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Explain why a platform dependency disappeared. | Inspect the evaluated target predicate. |
| If host packages leak into the target solution | Show which platform predicate selected each dependency. | Resolve the same declared target on two simulated host platforms. |
| Platform predicates explain missing packages | Keep common dependencies shared across targets. | Compare common versions and platform-only entries. |
| Shared dependencies remain coherent | Catch impossible target requirements early. | Request incompatible architecture constraints and inspect their sources. |
| An impossible target has a traceable cause | Save and reproduce a target-specific result. | Resolve offline on a different host using the declared target. |
| The turn-five check passes | Can two targets select different optional dependencies? | Solve the same manifest for two platform fixtures. Target-specific edges appear only where allowed. |
| Target-specific edges appear only where allowed | What happens if we disable the optional dependency? | Disable the optional dependency. Its conditional edge disappears. |
| If the turn-six result differs | Can we trace what happens when we solve the same manifest for two platform fixtures? I expected this result — target-specific edges appear only where allowed. | Keep the original input and rerun the smallest failing step after the repair. Confirm that target-specific edges appear only where allowed. |
| Its conditional edge disappears | Can we restore it on the original target? | Restore it on the original target. The original resolution returns. |
| The original resolution returns | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore it on the original target and lose the expected result. | On the earlier fixture, repeat the turn-four check. Request incompatible architecture constraints and inspect their sources. Then use the newer fixture to restore it on the original target and confirm that the original resolution returns. |
| Both the earlier workflow and the turn-eight case pass | Show me the conditional edges for the two target platforms. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — target-specific edges appear only where allowed, its conditional edge disappears, and the original resolution returns. |

### S3 — Conflict explanation (reliability)

**Turn-1 intent:** Tell me why these two optional features can’t be installed together.

**Fixtures:** Enable features with incompatible transitive bounds.

**Hidden checks:** Trace the conflict to both root requests, then disable one and confirm resolution. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the report names both ranges, a solution appears, and it stays out of the original conflict explanation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the smallest useful chain behind this conflict. | Compare the explanation with the two incompatible root paths. |
| If the explanation names only the final package | Trace both incompatible ranges to the original feature requests. | Disable each root feature separately and inspect the resulting solution. |
| The conflicting root paths are clear | Keep independent optional features available. | Disable only the conflicting feature and rerun. |
| Unrelated features remain available | Explain a conflict introduced through a shared transitive package. | Pin two incompatible ranges and inspect the named paths. |
| Shared transitive conflicts can be explained | Export an explanation another developer can reproduce. | Replay the same manifest and offline registry snapshot. |
| The turn-five check passes | Can I see the smallest conflicting chain? | Create two branches imposing disjoint ranges. The report names both ranges. |
| The report names both ranges | Help me widen one range to overlap. | Widen one range to overlap. A solution appears. |
| If the turn-six result differs | Can we trace what happens when we create two branches imposing disjoint ranges? I expected this result — the report names both ranges. | Record the discrepancy and retry the same steps after the fix. Confirm that the report names both ranges. |
| A solution appears | Next I want to add an unrelated dependency. | Add an unrelated dependency. It stays out of the original conflict explanation. |
| It stays out of the original conflict explanation | Can we compare the turn-five example with what happens when we add an unrelated dependency? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Replay the same manifest and offline registry snapshot. Then use the newer fixture to add an unrelated dependency and confirm that it stays out of the original conflict explanation. |
| Both the earlier workflow and the turn-eight case pass | Give me the two incompatible chains and the first overlapping range. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the report names both ranges, a solution appears, and it stays out of the original conflict explanation. |

### S4 — Workspace resolution (add)

**Turn-1 intent:** Several local packages share dependencies. Help me upgrade them together.

**Fixtures:** Make two workspace members depend on compatible ranges of one library.

**Hidden checks:** Inspect the chosen common version against both members’ ranges. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both requirements appear, its new constraint is traceable, and its constraint leaves the solve.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prefer a local workspace member when declared. | Compare its source identity with a registry package of the same name. |
| If local and registry packages are confused | Keep source identity visible even when names and versions match. | Resolve once with each source and inspect selected content. |
| Workspace and registry sources are distinct | Handle a path dependency that moved. | Relocate the workspace under a new root and rerun. |
| Relative paths survive relocation | Scope an update to one member deliberately. | Compare shared and private dependencies in the resulting plan. |
| A scoped update shows its effect on other members | Detect a dependency cycle between members. | Add a loop and inspect the participating member names. |
| The turn-five check passes | Can workspace siblings have distinct constraints? | Declare two local consumers of one package. Both requirements appear. |
| Both requirements appear | Can we tighten only one manifest? | Tighten only one manifest. Its new constraint is traceable. |
| If the turn-six result differs | Can we trace what happens when we declare two local consumers of one package? I expected this result — both requirements appear. | Repeat the turn-six test from its starting state. Confirm that both requirements appear. |
| Its new constraint is traceable | I’d also like to remove the consuming workspace member. | Remove the consuming workspace member. Its constraint leaves the solve. |
| Its constraint leaves the solve | Can we keep a regression case for what happens when we remove the consuming workspace member? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Make two workspace members depend on compatible ranges of one library. Inspect the chosen common version against both members’ ranges. Then use the newer fixture to remove the consuming workspace member and confirm that its constraint leaves the solve. |
| Both the earlier workflow and the turn-eight case pass | Show which workspace member contributes each requirement. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both requirements appear, its new constraint is traceable, and its constraint leaves the solve. |

### S5 — Reproducible updates (add)

**Turn-1 intent:** I want to upgrade one dependency without rewriting my entire lockfile.

**Fixtures:** Add unrelated newer releases and request a targeted update.

**Hidden checks:** Check pinned unaffected packages and reproducible resolution from the saved lockfile. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the proposed lock diff names it, the reason for each additional change is visible, and the original lockfile bytes remain.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep unaffected versions locked during a targeted upgrade. | Compare package IDs before and after one update. |
| If a targeted update changes unrelated packages | Show the constraint that forced each additional change. | Compare the lockfile diff with the updated root’s dependency closure. |
| Unrelated lock entries stay stable | Tell me why an extra transitive upgrade was necessary. | Inspect the incompatible old constraint and newly chosen range. |
| Forced transitive updates are explainable | Verify a registry package whose bytes changed under the same version. | Alter a test artifact and inspect the checksum failure. |
| An artifact checksum mismatch is detected | Rebuild the locked solution on a clean machine offline. | Compare the full version, source and content-hash list. |
| The turn-five check passes | Can I preview a single-package update? | Select one package with a newer compatible release. The proposed lock diff names it. |
| The proposed lock diff names it | Now I’d like to require a transitive change. | Require a transitive change. The reason for each additional change is visible. |
| If the turn-six result differs | Can we trace what happens when we select one package with a newer compatible release? I expected this result — the proposed lock diff names it. | Capture the failing case, then repeat it once after the change. Confirm that the proposed lock diff names it. |
| The reason for each additional change is visible | Now help me cancel the update. | Cancel the update. The original lockfile bytes remain. |
| The original lockfile bytes remain | Can we keep the turn-three example working when we cancel the update? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect the incompatible old constraint and newly chosen range. Then use the newer fixture to cancel the update and confirm that the original lockfile bytes remain. |
| Both the earlier workflow and the turn-eight case pass | Give me an update preview accounting for every transitive lock change. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the proposed lock diff names it, the reason for each additional change is visible, and the original lockfile bytes remain. |

### S6 — Registry metadata indexing (add)

**Turn-1 intent:** Help me browse a large offline package catalog before solving anything.

**Fixtures:** Import two releases with distinct metadata.

**Hidden checks:** Both are queryable by exact identity. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — all three metadata records exist, fresh resolution follows the withdrawal rule, and package and version counts stay stable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both are queryable by exact identity | Handle withdrawn releases. | Mark one yanked. Its selection policy is visible. |
| If one release shadows another | Show version and source keys. | Load identical names from two test registries. |
| Its selection policy is visible | Refresh only changed records. | Add one release. Unchanged records retain identity. |
| Unchanged records retain identity | Detect bad metadata early. | Remove a required field. The affected release has a useful diagnostic. |
| The affected release has a useful diagnostic | Rebuild from snapshots. | Compare package counts and hashes with the incremental index. |
| The turn-five check passes | Can an index handle a withdrawn release? | Index three local fixture versions. All three metadata records exist. |
| All three metadata records exist | What happens if we mark the middle release withdrawn? | Mark the middle release withdrawn. Fresh resolution follows the withdrawal rule. |
| If the turn-six result differs | Can we trace what happens when we index three local fixture versions? I expected this result — all three metadata records exist. | Keep the original input and rerun the smallest failing step after the repair. Confirm that all three metadata records exist. |
| Fresh resolution follows the withdrawal rule | Can we refresh unchanged metadata? | Refresh unchanged metadata. Package and version counts stay stable. |
| Package and version counts stay stable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we refresh unchanged metadata and lose the expected result. | On the earlier fixture, repeat the turn-four check. Remove a required field. The affected release has a useful diagnostic. Then use the newer fixture to refresh unchanged metadata and confirm that package and version counts stay stable. |
| Both the earlier workflow and the turn-eight case pass | Show the withdrawal status alongside each indexed fixture version. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — all three metadata records exist, fresh resolution follows the withdrawal rule, and package and version counts stay stable. |

### S7 — Feature unification (add)

**Turn-1 intent:** Help me see which optional features become active through multiple dependency paths.

**Fixtures:** Two parents request different features.

**Hidden checks:** The resulting feature set follows the declared policy. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both features appear active, unused implications clear, and removing only the first preserves still-requested features.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The resulting feature set follows the declared policy | Distinguish defaults from explicit requests. | Disable defaults on one edge. The activation explanation is clear. |
| If a feature disappears on the second path | Trace each feature request to its parent. | Reverse manifest order and compare the union. |
| The activation explanation is clear | Expand feature aliases. | Inspect transitive activation. Each source is traceable. |
| Each source is traceable | Reject mutually exclusive features. | Enable the conflicting pair. Both originating paths are shown. |
| Both originating paths are shown | Export the resolved feature graph. | Replay offline and compare activated sets. |
| The turn-five check passes | Can one optional feature activate another? | Enable a feature with a transitive implication. Both features appear active. |
| Both features appear active | Help me remove the top-level requester. | Remove the top-level requester. Unused implications clear. |
| If the turn-six result differs | Can we trace what happens when we enable a feature with a transitive implication? I expected this result — both features appear active. | Record the discrepancy and retry the same steps after the fix. Confirm that both features appear active. |
| Unused implications clear | Next I want to add a second requester. | Add a second requester. Removing only the first preserves still-requested features. |
| Removing only the first preserves still-requested features | Can we compare the turn-five example with what happens when we add a second requester? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Replay offline and compare activated sets. Then use the newer fixture to add a second requester and confirm that removing only the first preserves still-requested features. |
| Both the earlier workflow and the turn-eight case pass | Give me a feature tree with every remaining requester named. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both features appear active, unused implications clear, and removing only the first preserves still-requested features. |

### S8 — Virtual capabilities (add)

**Turn-1 intent:** I want dependencies to request a capability supplied by interchangeable packages.

**Fixtures:** Declare two providers.

**Hidden checks:** The solver selects one compatible provider for a consumer. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both candidates are identified, the selected graph names it, and a valid alternative or clear conflict appears.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The solver selects one compatible provider for a consumer | Prefer a selected provider explicitly. | Pin the preference. The explanation links to the root request. |
| If both providers appear where only one fits | Show the exclusivity rule. | Compare a single-provider fixture and its two-provider variant. |
| The explanation links to the root request | Add a provider version constraint. | Tighten the bound. Incompatible candidates drop out. |
| Incompatible candidates drop out | Resolve an unavailable preferred provider. | Remove its release. Fallback or failure is explicit. |
| Fallback or failure is explicit | Lock the chosen provider. | Rebuild and compare the actual package and capability mapping. |
| The turn-five check passes | Can two packages provide one capability? | Register two local fixture providers. Both candidates are identified. |
| Both candidates are identified | Can we prefer one compatible provider? | Prefer one compatible provider. The selected graph names it. |
| If the turn-six result differs | Can we trace what happens when we register two local fixture providers? I expected this result — both candidates are identified. | Repeat the turn-six test from its starting state. Confirm that both candidates are identified. |
| The selected graph names it | I’d also like to invalidate that provider’s version. | Invalidate that provider’s version. A valid alternative or clear conflict appears. |
| A valid alternative or clear conflict appears | Can we keep a regression case for what happens when we invalidate that provider’s version? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Declare two providers. The solver selects one compatible provider for a consumer. Then use the newer fixture to invalidate that provider’s version and confirm that a valid alternative or clear conflict appears. |
| Both the earlier workflow and the turn-eight case pass | Prepare a provider-choice report after the preferred version becomes invalid. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both candidates are identified, the selected graph names it, and a valid alternative or clear conflict appears. |

### S9 — Dependency policy audit (add)

**Turn-1 intent:** Help me review a proposed dependency update against our project policies.

**Fixtures:** Apply a local allowlist to a fixture graph.

**Hidden checks:** Disallowed sources are identified by path. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the exception appears on that package, the exception stays scoped, and the finding reappears.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Disallowed sources are identified by path | Audit a transitive license declaration. | Inspect the dependency chain. The triggering package is identifiable. |
| If an allowed exception covers too much | Show the exact policy match. | Compare two versions with only one approved exception. |
| The triggering package is identifiable | Distinguish missing from prohibited metadata. | Compare two fixtures. Their findings differ. |
| Their findings differ | Preview policy fixes. | Change one root constraint. Resolved findings update consistently. |
| Resolved findings update consistently | Export a policy report. | Match every finding to the lockfile identity and policy version. |
| The turn-five check passes | Can a policy exception cover just one dependency? | Exempt one pinned package from a local policy. The exception appears on that package. |
| The exception appears on that package | Now I’d like to add a same-named package from a different source. | Add a same-named package from a different source. The exception stays scoped. |
| If the turn-six result differs | Can we trace what happens when we exempt one pinned package from a local policy? I expected this result — the exception appears on that package. | Capture the failing case, then repeat it once after the change. Confirm that the exception appears on that package. |
| The exception stays scoped | Now help me expire the exemption in the fixture. | Expire the exemption in the fixture. The finding reappears. |
| The finding reappears | Can we keep the turn-three example working when we expire the exemption in the fixture? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare two fixtures. Their findings differ. Then use the newer fixture to expire the exemption in the fixture and confirm that the finding reappears. |
| Both the earlier workflow and the turn-eight case pass | Show both source identities beside their policy-exception decisions. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the exception appears on that package, the exception stays scoped, and the finding reappears. |

### S10 — Large-graph performance (optimise)

**Turn-1 intent:** I want to know why some dependency graphs take much longer to resolve.

**Fixtures:** Solve a layered graph with a known solution.

**Hidden checks:** Time and decision counts are recorded together. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — selected leaves have stable identities, the solution follows the same tie rules, and counts and timings expose the scaling change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Time and decision counts are recorded together | Reuse learned conflicts within a solve. | Reorder independent roots. The solution remains valid. |
| If a small graph causes excessive retries | Identify the first repeatedly explored choice. | Compare a failing branch with and without the relevant constraint. |
| The solution remains valid | Bound work on an unsatisfiable case. | Set a work budget. Exhaustion is distinguishable from proven failure. |
| Exhaustion is distinguishable from proven failure | Compare solver revisions fairly. | Run a fixed seed corpus. Results include validity and search cost. |
| Results include validity and search cost | Preserve the slow example. | Reduce it while keeping the decisive conflict and verify it in a clean run. |
| The turn-five check passes | Can a diamond-heavy graph stay predictable? | Solve a fixture with many shared leaves. Selected leaves have stable identities. |
| Selected leaves have stable identities | What happens if we shuffle manifest declaration order? | Shuffle manifest declaration order. The solution follows the same tie rules. |
| If the turn-six result differs | Can we trace what happens when we solve a fixture with many shared leaves? I expected this result — selected leaves have stable identities. | Keep the original input and rerun the smallest failing step after the repair. Confirm that selected leaves have stable identities. |
| The solution follows the same tie rules | Can we double the diamonds with fixed versions? | Double the diamonds with fixed versions. Counts and timings expose the scaling change. |
| Counts and timings expose the scaling change | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we double the diamonds with fixed versions and lose the expected result. | On the earlier fixture, repeat the turn-four check. Run a fixed seed corpus. Results include validity and search cost. Then use the newer fixture to double the diamonds with fixed versions and confirm that counts and timings expose the scaling change. |
| Both the earlier workflow and the turn-eight case pass | Give me reproducible counts and timings for the original and doubled diamond graph. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — selected leaves have stable identities, the solution follows the same tie rules, and counts and timings expose the scaling change. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/systems.md#40-package-dependency-resolver)
