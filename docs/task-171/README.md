# Native transition qualification for Shared Governance 13.0.0

The owner choices in [#171](https://github.com/jresearchsoftware/shared-governance/issues/171)
apply after acceptance. This implementation uses the prior accepted revision
`538725500e9561aeb867a87bc77f89aeef88ca7f` and its original individual permissions.
The [migration analysis](https://github.com/ailev/FPF/blob/a2f5bb3e788518b996f6b48e4c57fa5e7ad63c15/DPFs/Engineering%20DPF%20Suite/SYSTEMS-ENGINEERING-PRINCIPLES-FRAMEWORK.md#L11115-L11274)
uses SYSE.29 at `a2f5bb3e788518b996f6b48e4c57fa5e7ad63c15` to distinguish
release of the receiving contract from withdrawal of old recovery capabilities.

| Obligation | Receiving owner or retained route |
| --- | --- |
| Durable authority and owner choices, bounded assignments and recovery | Shared [Task Handoff](../../packages/development-governance/vibevm/vibespecs/protocols/task-handoff.md) owns the principles. The Skill and local binding implement the single Native route using actual Issue and result records. |
| Qualify whole results and correct within scope | The Developer provides evidence, including CI and warnings. An eligible Reviewer uses the full separately adopted methodology and assesses the current exact result. Coordinator owns correction and rereview. Direct and Deliberative govern verdict timing. |
| Authorized publication, integration and closure | The project [Native binding](../native.md#publication-and-integration) owns the local delegation, identity and guard. The [release policy](../releases.md) owns verification of exact publication. An earlier Ready state or approval for another result cannot confer acceptance. |
| Prior admitted work or uncertain external effects | [Retained recovery](../manual-task-handoff.md) identifies original authority, proof and live capabilities. Frozen packages, prior working scripts and historical docs remain retrievable by Git revision. Existing recovery workflow bytes and manifests are preserved. |
| Role delivery and Clean install and upgrade evidence | [Relay adoption](../relay-skill.md) records immutable release identity, all six official roles, retirement of the six local predecessors, reused runtime evidence, and the still-open #415 boundary. |

## Check scope and scenarios

| Scenario | Evidence and limits |
| --- | --- |
| Normal PR | [PR #172](https://github.com/jresearchsoftware/shared-governance/pull/172) records branch publication, Draft, exact-head CI and handoff under the **prior** binding. Its live evidence records review and later transitions as they occur. |
| Correction and changed result | Walk the same PR and original participants through Draft before editing, a normal fast-forward to changed head B, verified Ready B and fresh complete review B. Review A remains on A. The adoption makes no new workflow machinery. The initial change from `a24195c` to `fb225ac` was a real fast-forward while Draft. The review returned updated #415 evidence and missing historical link anchors for correction. The PR records the revised exact head and independent follow-through. |
| No-PR report | The unchanged Relay runtime fixture used an attributable bounded artifact and a fresh independent review with no synthetic PR, as documented in [the upstream qualification](https://github.com/jresearchsoftware/codex-relay/issues/367#issuecomment-8179883982). In the 13.0.0 route the identified report and verification belong on the existing Issue. For a held publication condition, even successful report review leaves that condition open. |
| Interrupted handoff | With a lost Ready acknowledgement, read back the same PR and head before repeating any write. Matching Ready means proceed with review. Changed head means reconcile authority/diff and request review of the actual result. In a read-only probe, PR #172 was really Draft at `fb225ac`. With a modeled lost acknowledgement for `a24195c`, the mismatch required reconciliation. With the matching expected head, it permitted only the verified transition under authority. A modeled approval for the earlier head supplied no current acceptance. |
| Historical version and links | Leave earlier packages, docs/task evidence and live recovery transport untouched. Current links resolve in the current tree. Only byte-identical frozen task evidence can use a removed path found at the frozen source commit. Follow relative links from [that historical source tree](https://github.com/jresearchsoftware/shared-governance/tree/538725500e9561aeb867a87bc77f89aeef88ca7f) when browsing those records. |

## Closure follow-up

[#138](https://github.com/jresearchsoftware/shared-governance/issues/138) proposed
an evidence-gated canonical-only switch after consumers migrated. The owner
selected removal of the *entire* structured closure vocabulary in this new
major version. That supersedes the proposed spelling-only transition for this
producer's new work. It does not show consumer migration or authorize any
consumer rollout or Issue closure. Keep historical meanings and linked evidence.
The authorized tracker owner can disposition #138 as superseded when the
accepted and verifiably published result supports that disposition.
