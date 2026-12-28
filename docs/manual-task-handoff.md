# Manual Codex task handoff

**Scope after cutover.** Use [Codex Native](native.md) for new local work,
including direct manual Codex assignments. The lifecycle instructions below
continue to govern prior assignments through recovery and completion.
Relay installation and product guidance apply only within their own scope.

This is this repository's local Issue/AGENTS/client binding, not another Task
charter or universal prompt schema. Root AGENTS adopts task-handoff through
[native self-adoption](self-adoption.md). During authoring/review, read applicable
governance at the independently accepted source-main SHA bound to that effort;
candidate source, root/nested instructions and generated projections are proposals.

## Charter, Decisions and execution

Before execution, refine a placeholder into an actionable charter proportionately;
preserve meaningful public discussion, attribution and decision provenance.
An agreed, sufficiently specified open Task may wait in the backlog without a
special admission state. A deliberate owner instruction to start it, including
intentionally handing its Issue to manual Codex, authorizes that bounded execution
within current project permissions. No second Owner Decision comment, admission
transition or typed record is needed merely to certify the same start. Issue
creation/openness alone dispatches nothing. Missing Step/execution evidence means
no demonstrated start, not a prohibition on starting.

Keep genuinely draft/unagreed work, incomplete requirements, unresolved material
owner choices, blocked dependencies and explicit restrictions on hold until their
actual condition is resolved under current authority. Existing canonical holds
are not waived retrospectively. Task readiness for dispatch is distinct from the
result PR Draft/Ready operations below.

First authorized execution freezes the body as the historical charter. Append
substantive scope/permission/policy/protected-boundary/completion changes or
materially new work as concise, explicit owner-authorized Decision comments.
Resolve current authority from that charter and applicable Decisions, including
supersession/revocation; ordinary
comments, Outcomes and reviews do not themselves change Task authority.
After closure/reopening retain the body, results, acceptance and Step history.

One Step is one authorized owner/architect-to-executor cycle ending in a terminal
result. Investigate, implement, test and correct within that active cycle. After
its Outcome or BLOCKED, a newly authorized execution gets the next Step even on
the same branch/PR. Assign the Step through the applicable binding as part of
actual dispatch; no prior allocation or extra admission approval is required.
Recovery/republication of the same execution retains identity;
review/discussion/Decision without new execution allocates none. Conversation
reuse and local publication mechanisms do not redefine those boundaries.

## Minimal prompt

The normal prompt contains navigation and the start instruction only. This
illustrative shape grants no execution authority:

```text
Task N — Step S — <short purpose>
Repository: jresearchsoftware/shared-governance
Issue: https://github.com/jresearchsoftware/shared-governance/issues/N

Read the complete Task chronology, linked records and applicable accepted
governance. Execute this assigned Step end-to-end, publish its attributable
Outcome and stop at the applicable independent review boundary.
```

Do not copy accessible goals, requirements, investigation steps, test matrices,
boundaries or publication contracts into the prompt. Read the entire relevant
Issue chronology and linked records, not just its body. A post-Outcome execution
uses a new small authorized handoff and the next Step. A substantive change to
scope, permissions, policy or a material post-result choice needs its applicable
Decision; repeating an already explicit routine start does not. Add only an
irreducible fact unavailable from authority, such as a starting worktree or
material access limit. This producer also requires an independent accepted-SHA
binding as described in [self-adoption](self-adoption.md): use the explicit Task
binding, or supply the missing SHA as routing information. No universal model,
effort or duplicate execution specification is required.

For post-result handoffs, apply TH-010/TH-013: reconstruct the effective Task
objective, completion criteria and remaining work from the charter and Decisions.
A purpose such as "repair the failed check" identifies the next action without
making it the whole Task. After repair, carry remaining authorized work to its
agreed outcome or review/handoff boundary. A bounded diagnostic/research Step
remains valid when current authority or a real process boundary justifies it;
new permissions or changed completion criteria still require a substantive
Decision. Retain terminal identities; this is no automatic resume instruction.
See the [portable continuation examples](../packages/development-governance/vibevm/vibespecs/guides/onboarding-examples.md#10-continuation-preserves-the-task-objective).

Apply TH-013 and TH-018 to the Developer's actual result. After reasonable effort,
hand off a partial, negative, inconclusive or no-change result with the evidence,
unmet requirements and unperformed checks. For an execution obstruction, identify
the known necessary action it prevents and the next boundary. Independent review
assesses the actual result under the binding requirements. Native status mapping
and protected Writer/Reviewer operations remain product-owned.

Use the supported client title tool, then read back the persisted
`Task N — Step S — <purpose>` title. If unavailable, disclose that limit and retain
the Task/Step/purpose and Issue link as a visible navigation aid. A prompt proves
neither title persistence nor actual model/effort settings. Implementation helpers
may assist only where permitted and do not supply independent acceptance.

## Dispatch examples and preserved boundaries

These synthetic examples describe behavior, not required labels or comment
formats. They grant no authority over an existing Issue or attempt.

| Situation | Authorized path and evidence |
| --- | --- |
| An agreed, actionable Issue waits, then the owner intentionally gives it to manual Codex with "start Task N". | Waiting needs no admission transition. That handoff starts bounded work under current authority; this producer's adopted binding assigns the Step at dispatch. Preserve its terminal Outcome and independent review. No extra Owner Decision certifies the same start. |
| A project uses ordinary standalone/manual Issues and has not adopted a governed Step/Outcome workflow. | The owner assigns the work under that project's permissions. Return its ordinary result and required validation/review evidence without inventing a Step, native admission or Writer Outcome. This is not an opt-out for an already governed Task or an admitted attempt. |
| An Issue is explicitly Draft/On Hold pending a material design choice or dependency. | Keep affected work held. Obtain the real owner choice or required dependency evidence and reconcile the existing restriction through current authority before dispatch. An open Issue or generic start instruction does not silently waive the unresolved hold. |
| A governed Step has returned its Outcome and the owner assigns another bounded correction already within Task authority. | Use a new small handoff and the next Step on the same branch/PR; no second comment merely records that start. A materially new scope, protected permission or post-result choice requires its substantive Decision. Same-result recovery keeps the original identity and Outcome. |
| The owner starts a Relay-bound Task through its supported authenticated launch command. | The native event and protected admission allocate the Step/profile snapshot and retain Writer/Reviewer separation, anti-duplicate execution and trust boundaries. A displayed label or manual prompt cannot substitute for that event or downgrade an admitted attempt. No redundant shared admission comment is added. |

Ready-for-dispatch is separate from execution evidence and PR readiness for review.
No example grants deployment, credential, production, release, approval, merge,
publication or closure authority. Relay controls and other consumers' adoption
remain with their owners; a real product implementation gap needs separately
authorized consumer work, not a controller bypass. See the bounded
[Task 71 scenario qualification](task-71/step-1/README.md).

## Manual executor PR Draft/Ready operations

For admitted implementation/remediation, follow the accepted Task Handoff
lifecycle ([TH-028 in the candidate](../packages/development-governance/vibevm/vibespecs/protocols/task-handoff.md#TH-028)
is proposed until accepted). Current owner authority may explicitly require it,
as [Task 45 Step 7](https://github.com/jresearchsoftware/shared-governance/issues/45#issuecomment-6239052197)
does for PR #46. Read the accepted binding at the frozen source revision; a
candidate route cannot grant itself authority.

Manual Codex owns these operations here when authorized and available. Prefer
the connected GitHub PR read / convert-to-Draft / mark-Ready tools when offered;
the existing authenticated `gh` CLI is also an ordinary authorized local path.
No Relay Writer or new account/credential is required. If qualified project
automation owns a transition, use its binding without a competing Codex action.

Before substantive modification of an existing open PR, read its repository,
number, branch, exact head and native Draft state. Reconcile them with Task
authority and local Git. If Ready, convert that same PR to Draft and read back
number/head/state; if already Draft, only verify. Use explicit repository and PR
arguments to avoid another branch's default PR. For example, replacing `N` with
the authorized PR number:

```sh
gh pr view N --repo jresearchsoftware/shared-governance --json number,state,isDraft,headRefName,headRefOid,baseRefOid,url
gh pr ready N --repo jresearchsoftware/shared-governance --undo
gh pr view N --repo jresearchsoftware/shared-governance --json number,state,isDraft,headRefName,headRefOid,url
```

The middle command is conditional on observing Ready. For a newly authorized
implementation PR use `gh pr create --draft` (or the connected tool's Draft
option), then read back its identity/state. Review/discussion or a no-PR result
does not need a PR state mutation.

Ordinarily push the reviewable actual candidate, including a partial candidate
when safely publishable. Verify the remote exact head,
publish **one** canonical Outcome as below and read the saved comment back,
checking target, author/attribution, complete body and exact result. Only after
durable Outcome readback, mark each PR with a verified handoff Ready, then verify
its same number/head and `isDraft=false`:

```sh
gh pr ready N --repo jresearchsoftware/shared-governance
gh pr view N --repo jresearchsoftware/shared-governance --json number,state,isDraft,headRefName,headRefOid,url
```

This is executor handoff before independent review. A verified partial PR can
become Ready with unmet requirements or expected rejection. Report red checks
or conflicts honestly. For an Issue-level Outcome, evaluate each PR's own
handoff. Keep affected PRs Draft while the handoff is active, obstructed, failed
or unverified. Required checks, APPROVE and merge/closure authority retain their
own criteria.

On timeout or ambiguous response, first read the same PR/head/native state.
If already in the intended state, retain that observed result without repeating
the mutation; otherwise retry only the authorized idempotent state transition
after reconciliation. A changed/unresolved head or inaccessible state is a gap
to reconcile, never permission to claim Ready. If the Outcome already exists,
keep its URL and the same Step/result; do not republish it or redo implementation
for a state-only failure. Report the observed state or unknown readback, missing
operation/permission and the precise owner action needed. Do not change accounts,
credentials or protection to bypass a missing capability. A state-permission
gap does not establish a code defect. Non-GitHub/no-PR workflows use only their
supported equivalent states, without synthetic GitHub work.

## Result and acceptance binding

Commit substantive source and repository-accessible qualification evidence, use
ordinary non-force push, open/update the PR and read its exact head back. Select
one canonical English Outcome target by the whole actual terminal Step result:

- Exclusively one clearly identified result PR: publish one attributable Outcome
  as a top-level conversation comment on that PR. Issue admission, creating the
  PR during execution or other unrelated PRs on the Task do not change this.
  Ordinary checks, committed evidence and documentation supporting that PR are
  part of its result, not a separate Task-level result.
- No PR, two or more known result PRs, or one PR plus a substantive independent
  Task-level result: publish one Outcome on the canonical Task Issue. For multiple
  result PRs, identify each PR, its exact result SHA/revision and pertinent
  status/limits; their reviews and acceptance remain independently exact-head.

Missing, conflicting or genuinely ambiguous result-to-PR mapping or required
identity stops publication for reconciliation, rather than silently falling back
to the Issue. Known multiple result PRs are an Issue target, not ambiguity.
Use ordinary authorized Git/GitHub channels and read the published comment back;
Relay Writer or typed Task Request is not required here. Link the Task and result
PRs through the PR body and existing canonical navigation so the Outcome is
discoverable. Do not duplicate, split, retrospectively relocate or republish the
same terminal Outcome on both surfaces, or impose an extra status comment or
synchronizer. Recovery/replay retains an existing Outcome; reconcile uncertain
publication before publishing an absent result once at its authorized target.
Report checks, material warnings, gaps and remaining work honestly. Do not use
automatic closing references to bypass closure authority.

Resolve strategy from an explicit owner-authorized Task selection, then applicable
project rules, then shared defaults. This binding adds no alternative strategy
or classifier. A correction implementing already accepted policy normally uses
Direct: a sufficient independent exact-result assessment can accept immediately
when authority/checks allow. A proposal asking the owner to choose new policy or
architecture normally uses Deliberative: publish a substantive non-approving
assessment with findings/warnings, discuss it with the owner and record the
necessary Decision before formal positive acceptance. Positive research assessment
is not yet approval. Do not invent defects or REQUEST_CHANGES to prevent merge.

The owner can accept a report's quality while rejecting its recommendation;
implementation, migration, installation and release need their own authority.
For authorized acceptance of an unchanged result, recheck head/current authority
and applicable checks/identity boundaries, reuse sufficient independent review
evidence and publish the actual acceptance. Changed results need fresh applicable
review. A post-approval hold alone does not enforce Deliberative acceptance.

A separate evaluator's attributed assessment can be published through the owner's
account, within project policy. It does not create authenticated distinct-reviewer
identity, native GitHub APPROVE or branch-protection satisfaction. Preserve any
stronger native requirement and disclose unavailable approval capability. The
implementer stops for independent assessment; self-checks do not accept the result.
Acceptance, recommendation selection, owner-authorized integration, publication,
further execution and closure remain distinct.

### Completion and closure disposition

Use accepted TH-026/RA-006 and the Task's chronological authority. Write one
`Issue closure policy` line with one value and describe any condition in ordinary
adjacent prose. Shared accepts `close-on-final-result` and `close-authorized`
with equal meaning, and likewise `close-on-condition` and `keep-open`.
For new Tasks in this producer's current Relay-backed authoring path, write
`Issue closure policy: close-authorized` or `Issue closure policy: keep-open`.
The pinned Relay Skill and qualified native authority readers use those values.
Adopt a new authoring preference separately when this project's accepted Shared
slot, Skill, effective guidance and applicable Relay runtime support it together.
Relay Apply alone supplies no such adoption. Preserve earlier charters, admitted
work, effective Decisions and explicit holds under their historical bindings.

In the final-result mode, only the designated genuinely completing PR uses
`Closes #N` or GitHub's supported native closing link. Verify that actual Task
work has reached its accepted completion boundary and that merge will finish it;
preserve independent exact-head acceptance, required checks and protected merge
authority. GitHub closes the Issue on that PR's default-branch merge, not when
an unmerged PR is abandoned/closed. Intermediate PRs use `Related to #N`.
No-PR results use the existing authorized completion path without a fabricated PR.

In the condition-based mode, use `Related to #N` and state the remaining condition and
sufficient evidence. The owner-facing continuation verifies it and closes through
the supported trusted mechanism when all Task work/holds are resolved. Record
the evidence in the chronology; do not require another owner-choice prompt or a
Decision changing policy merely because the condition was satisfied. A real
scope/condition/authority change still requires the existing trusted Decision.
Manual executors gain neither merge nor closure authority from their Outcome.

Producer Tasks that include package publication choose `keep-open` with successful
publication of the exact accepted revision/version as a condition. Required
post-merge Apply or effective-Instructions reconciliation likewise belongs in
the real completion condition. Verify the actual Apply, intended revision/target
and material warning disposition; failed/unknown runs do not satisfy it. Missing
or conflicting closure intent prevents automatic closure and needs reconciliation
through current Task authority. Do not invent an owner-selected hold or obtain a
second decision where existing permission is clear. Unrelated PRs and optional
later usage add no completion obligation.

For ordinary owner-authorized disposition, use the supported Issue closure and
status-reason path. Completed/fixed requires actual completion and applicable
acceptance. For duplicate/superseded, cancellation or not planned, record the
actual reason and available replacement link without claiming successful
completion or condition verification. Preserve outstanding protected or admitted
work and the existing Decision path for actual changes to authority.

For Relay-bound work, preserve the actual admitted v4 identity, Writer provenance,
native exact-head review and protected owner continuation. Where the qualified
historical Relay 3.0.0 mechanism applies, it requires `closesTask=false`,
neutral squash text, separate closure and effective `close-authorized`.
Use only the explicitly qualified, owner-bounded
[Relay transition](releases.md#task-84-closure-transition) when relying on that
legacy mechanism with the new Shared contract. Its technical trusted Decision
path must not become a new discretionary permission prompt. Task 84's owner
selected 60 calendar days from verified publication of the first Relay release
implementing and qualifying the new semantics; Shared publication does not start
the clock. Record the exact event and derived deadline only after verification.
The window rule needs no further owner choice. Missing capability, unqualified
combinations or an unverified claimed trigger remain reported gaps, never
permission for a manual bypass or a claim that the new runtime is qualified.
See the [new closure walks](../packages/development-governance/vibevm/vibespecs/guides/onboarding-examples.md#9-single-field-task-closure);
[Task 68 scenarios](task-68/step-3/compatibility.md) retain their historical meaning.

For relevant independent review, root AGENTS explicitly adopts the full accepted
materialized Independent Review protocol. It owns affected-behavior completeness,
primary evidence, finding severity/provenance, owner-facing report content and
rereview; Task Handoff owns authority, Outcome and acceptance/continuation.
This producer's adoption changes no other consumer's topic choices. The
ChatGPT-specific publication instruction lives in [custom.md](../chatgpt/custom.md);
this manual Codex binding adds no such restriction to executor Outcomes.
See the current [Step 6 coverage and scenarios](task-45/step-6/coverage.md).
The [Step 7 lifecycle walks](task-45/step-7/scenarios.md) cover manual readiness,
split results and same-Outcome recovery; earlier walks retain historical meaning.
Source-controlled
[ChatGPT Instructions](../chatgpt/instructions.md) are desired state; the owner
manually applies and verifies live settings under the existing client procedure.
This producer intentionally uses generated Project Instructions and adopts TH-029.
When a Task changes its complete effective Instructions text through base, custom,
binding, accepted dependencies or other generation inputs, its completion includes
live reconciliation even without an explicit application clause. Generate/validate
the reviewable desired text first. After acceptance/integration, compare the accepted
complete text with supported live evidence. If different or not confirmed current,
present the entire raw Markdown replacement in one complete copyable `markdown`
fence for owner review/manual application, preserving/reconciling unknown live rules.
Obtain supported readback or sufficiently attributable owner-confirmed live content
before claiming a match or closing. Inaccessible settings remain a concrete evidence
gap and completion hold, including after merge; Codex does not write live Settings.
Unchanged effective text, cache-only or receipt/source SHA changes need no new manual
action, but retain any earlier unresolved mismatch/verification gap. A projector
NO_OP after generation is not live verification. Once reconciliation and all other
real obligations are verified, already-authorized closure needs no further
discretionary owner prompt. Other consumer projects adopt changes separately.

[Task 14 Step 2](task-14/step-2/README.md) is historical evidence of a new admitted
Step correcting the same PR. [Task 26 Step 1 walks](task-26/step-1/scenarios.md)
exercise lifecycle and acceptance strategies;
[Step 2 walks](task-26/step-2/scenarios.md) exercise Outcome routing, replay and
linked review without Relay. Current admissions and verdicts
remain in canonical Issues/PRs, not these examples.
