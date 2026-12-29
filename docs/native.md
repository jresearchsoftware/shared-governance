# Codex Native for Shared Governance

This local binding implements [#167](https://github.com/jresearchsoftware/shared-governance/issues/167)
on the [Native foundation](https://github.com/jresearchsoftware/shared-governance/issues/143#issuecomment-8155673328).
It applies after integration into accepted main. Use the [accepted source](self-adoption.md)
for every assignment, including review of changes to these instructions.
Candidate role files cannot authorize their own use or acceptance.

## Choose the route from the Issue history

Check the Issue, linked PRs, decisions and any active run before starting.
Complete or recover an existing assignment under its original accepted rules
and identity, including [manual handoff](manual-task-handoff.md) or
[Relay](relay-skill.md) as applicable. Preserve original publication and
review channels. Reconcile an uncertain run or write before doing it again.
This includes the transition itself. An unstarted backlog item can use Native
once authorized, respecting any existing holds and explicit conditions.

For new assignments work directly in Codex. No ChatGPT Project Instructions,
Relay launch, numbered Step, typed Decision, machine Outcome, executable
change request or closure field is needed. Retained files and installed
automation do not trigger their use. Do not start a parallel Relay run.

## From assignment to result

Resume the original role, assignment, target and title. Explicit assignments
and retained handoffs precede defaults. For a fresh unassigned root, use the
actual project environment. Debian starts as Task Coordinator awaiting an
assignment. Windows, other and unknown targets start as Project Manager (PM).
A Windows client connected to a Debian project uses Debian. A shell command
through WSL or SSH never changes the role.

After integration verify that the trusted Project Root contains the accepted
revision. Start a fresh session there to load changed project configuration
and newly assigned roles. An existing PM can reread accepted guidance without
losing history. Do not assume that rereading reloads feature flags or replaces
instructions in an existing child. Preserve active assignments.

Select the corresponding native type from [.codex/agents](../.codex/agents)
when available. Use the accepted boot and [project rules](../AGENTS.md)
for applicable protocols, FPF, delegation, models and effort. Role names do
not set profiles or grant permissions. Respect Subagents Off and runtime limits.
Use a fresh context for each new Developer and Reviewer assignment. Select
the role by its TOML name, including `project_manager` and `coordinator`.
If named types are unavailable, pass the accepted role instructions explicitly
in a permitted separate context. If delegation is unavailable, retain direct
manual Codex work within scope and arrange separate evaluation through an
authorized channel. Report the specific missing capability if blocked.
An implementation helper cannot independently evaluate its own result.
If the client treats every child as an implementation helper, arrange review
in a separate authorized Codex conversation. Keep acceptance pending until
an eligible evaluator returns. Never promote a helper check to approval.

## Project Manager

Stay in the owner's conversation. Distinguish inquiry, planning and backlog
capture from a clear instruction to start or resume work. Handle routine
questions proportionately. For tracked work maintain the local Issue with
the goal, requirements, boundaries, completion conditions and attributable
owner choices. Preserve rationale and prior decisions. Check dependencies,
workspace, review and publication feasibility before relying on them.

For authorized tracked work start or resume one Task Coordinator
(`coordinator`) per assignment. Prefer the approved Standard Debian App
Server project for this repository. Verify the actual host, repository
and accepted root. Use a privileged target only for separately authorized
work requiring it. Preserve explicitly selected local or manual execution.

Within client permissions, PM uses the Codex App project list and existing
threads to find the original assignment. For a new assignment use the
supported create-thread operation with the verified project,
`environment.type = worktree` and an explicit Coordinator assignment.
Verify the destination, checkout and receipt. Preserve the private thread
and turn reference. Use wait/read on that conversation and the authorized
send operation for follow-up. Resume the same thread after a pause.
For local work use an authorized isolated checkout with a separate root
conversation. A checkout alone cannot receive assignments.

A nested Coordinator is suitable only if it can dispatch both participants.
The Windows CLI 0.180.0 fixture lacked the spawn tool at child depth one.
If no authorized separate root or capable nested route is available, PM
reports the missing operation or permission, keeps responsibility for
resumption and continues only permitted direct work. Never change personal
limits or duplicate an active assignment to force delegation.

Give the Coordinator the Issue, accepted SHA, target, allowed effects, holds
and required evidence. Leave Developer and Reviewer dispatch to Coordinator.
Do not start a parallel assignment if the original may still be active.
Follow returns through the participant responsible for each remaining gap.
Bring reserved choices to the owner with alternatives and a recommendation.

## Coordinator

Manage one explicit assignment. Verify repository, target, worktree, Git
directory and common directory, branch, HEAD, pending changes and any
existing PR. Preserve unrelated work. Use separate branches for independent
changes and serialize overlapping writes. Give a fresh `developer` the
assignment, accepted source, checkout, write scope, decisions, checks and
publication permissions. Keep the participant and workspace mapping private.
Never publish private thread identifiers or transcripts.

On return, reconcile the actual result, outstanding messages and evidence
against the goal. Request missing proof from its owner. Once reviewable,
**assign a fresh independent reviewer** without waiting for the owner to
arrange review. Supply the live Issue, applicable decisions, accepted base,
full result SHA or identified report, evidence, known gaps, prior findings
and publication limits. Verify receipt and follow the [review loop](#review-loop).
For example, after a Ready handoff, send the `reviewer` the PR and full SHA,
request an independent assessment of the complete change against the Issue
and ask for evidence and outstanding findings. Wait for the return or use
supported wake delivery. Route a correction to the original `developer`,
then send the revised SHA and check evidence back to that Reviewer.
A Ready flag, requested review, or silent thread is insufficient.
If a separate review conversation is needed, Coordinator uses the same
authorized create, verify, wait and resume procedure with a fresh Reviewer
assignment and read-only source scope. If the operation is unavailable,
Coordinator keeps review pending and escalates the specific capability to
PM. Do not silently leave reviewer selection or follow-up to the owner.

## Developer

Trace the change through normal entry points, indirect consumers and recovery.
Use the [contribution checks](../CONTRIBUTING.md) and focused behavioral
evidence. Compare failures against accepted behavior. Fix in-scope defects
and verify the failing case and previously working paths. Preserve useful
partial results and identify the next safe action if interrupted.

For existing PR work verify the branch and exact head, ensure Draft before
editing and read it back. Inspect introduced paths, modes and content.
Commit and push normally without force when authorized. Create or reuse
the same Draft PR. Include `Execution workflow: Native`, the Issue link,
assignment attribution, head, behavior, checks, limitations and handoff
status in the PR. Verify
repository, author, base, branch, head and body before marking the completed
candidate Ready. Keep incomplete or uncertain work Draft. Read back Ready
and the same head. Return the result to
Coordinator and own CI through completion, including annotations and relevant
skips. Reuse valid exact-result checks. Correct in-scope failures even if
review has already started.

## Reviewer

Accept an initially fresh assignment only if independent of implementation.
Disclose prior involvement or conflict and request replacement if necessary.
Read the full accepted [Independent Review protocol](../vibevm/vibedeps/org.jresearch.ai.development-governance/12.5.5/vibevm/vibespecs/protocols/independent-review.md).
Inspect live requirements, the complete result and primary evidence. Trace
indirect consumers, failure and recovery paths. Challenge assumptions and
test realism. Aggregate findings with severity, authority, origin, exact
comparison, evidence, impact and what would resolve each. Separate introduced
defects, inherited problems, proof gaps and optional improvements.

Return your judgment directly to Coordinator. Honor the explicit acceptance strategy.
Use Direct for routine implementation of agreed policy unless specified
otherwise. For policy or architecture choices use Deliberative by default.
For Deliberative work return a substantive non-approving assessment through
Coordinator to PM for owner discussion. Await the recorded disposition
through that same chain before final acceptance. A pending decision is no defect. Acceptance of a report
does not adopt its recommendations.

## Review loop

1. Review and CI can overlap. Resolve required checks, material warnings,
   outstanding clarifications and evidence gaps before approval. Review every
   source change independently. Coordinator cannot override the verdict.
2. For actionable findings, Coordinator gives the same Developer the findings
   and affected revision. Continue in scope on the same branch and PR without
   a new launch or formal CR. Developer returns to Draft before editing,
   corrects, validates and hands back the new verified head. An internal
   correction need not wait for public posting of a negative review.
3. Return to the same Reviewer by default. Assess the complete current
   result, including coupled behavior. Reconcile each finding as resolved
   or open and distinguish regressions, earlier misses and changed criteria.
   Reuse applicable evidence. A changed head invalidates prior acceptance.
   Repeat until resolved or a concrete authority, evidence or capability
   gap needs PM action. Change approach when work stalls.
4. For reports without a PR, record or link the identified result on the
   Issue. Record evaluator, revision, findings, verification gaps and judgment
   there under the applicable publication rules. Preserve earlier versions
   and assessments. Return corrections to the author and independently
   reassess the identified replacement and affected evidence. No artificial commit is needed. For several PRs,
   track each head, checks and acceptance separately on the Issue and verify
   the combined goal before completion.

## Publication and integration

Use only authorized GitHub channels. If the Native GitHub broker is available
and enabled here, explicitly select Writer for development and Reviewer for
review with this repository. Follow the [broker procedure](https://github.com/jresearchsoftware/codex-relay/blob/aab3981e762ee5188041f4cc836076df5c1ed5cb/deploy/native-github/README.md)
with `relay-native-github writer jresearchsoftware/shared-governance` or
`relay-native-github reviewer jresearchsoftware/shared-governance` as the
command prefix. Verify actor identity and scope. Otherwise use
the existing authorized project channel within its capabilities. Never borrow
an identity or infer access from role files.

Reviewer refreshes authority and head before posting an English review bound
to the full `commit_id`. Use APPROVE or REQUEST_CHANGES only for the actual
judgment with applicable authority. Preserve the [local publication boundary](../chatgpt/custom.md)
in the Native conversation. Before publishing a negative review, Change
Request, REQUEST_CHANGES or CHANGES REQUIRED, show the owner all findings,
discuss them and wait for explicit authorization to publish. Keep the
classification intact. This restriction excludes ordinary executor results,
neutral decisions and authorized positive Direct approval.

For example, Reviewer returns all findings on head A privately to Coordinator.
Coordinator relays the complete assessment and revision to PM. PM presents
them in the owner conversation and records the actual decision. If the owner
withholds publication, PM relays the hold through Coordinator to that Reviewer.
Keep the findings private and continue authorized internal corrections.
Send explicit permission back through the same chain, check its scope before
posting, and never apply permission for A to a different assessment on B.

Record evaluator and publisher, verify repository, actor,
review ID, state, commit and current head. An attributable COMMENTED assessment
via the author account cannot supply native approval. If stronger identity
or permission is required and missing, keep that action pending. Return
evidence and limits through Coordinator to PM.

PM integrates only with applicable owner authority. Refresh scope, holds,
repository, destination, source branch, Ready state, accepted full head,
independent verdict, required identities, checks, warnings, integration risks
and downstream effects. For authorized squash use an atomic expected-head
guard. Reassess base movement separately. Verify merged head, squash SHA,
destination, Issue and applicable post-merge checks. Confirm any remaining
publication, deployment or settings obligations separately under their own
authority. Use a closing link only for authorized completion on merge.
Otherwise keep the Issue open until all agreed conditions hold and closure
is authorized. Verify the resulting state and report links and limitations.

## Architect

Advise on a concrete technical choice. Trace guarantees to their owners,
actual behavior and callers. Compare adequate alternatives, including
recovery. Give a distinguishing example, a practical check, a recommendation
and evidence that would overturn it.

## BigBoss

Challenge uncertain scope or repeated work. Identify the user benefit,
authority, transferred responsibilities, operating costs and simplest
sufficient option. Say what can proceed and what decision remains with
the owner, including the cost of leaving it open.

The participant with the question consults either advisor directly, follows
up in the same context and owns the disposition. Reviewer retains judgment.
Neither advisor is a mandatory stage. Escalate material disagreements or
changes to requirements through PM.

## Clarification and recovery

Accept clarifications through PM or directly in the active Coordinator
conversation. PM forwards them to the original Coordinator. Coordinator
acknowledges the sender, routes the update to the participant, verifies their
interpretation and adjusted action, and updates Reviewer. Reconcile late or
duplicate input against current criteria before handoff or integration.
Delivery alone does not prove execution.

[Project configuration](../.codex/config.toml) requests wake on agent messages
in supported trusted sessions. On any return, including after idle, match
sender, assignment and revision, inspect the result and continue outstanding
work. Wake applies within an agent tree. For separate App conversations use the
authorized wait/read operations on the original assignment. If wake is
unavailable, check the original conversation directly.
After a pause or ambiguous write, reconcile participants, workspace, refs,
PRs, reviews, checks and external effects before retrying. An idle parent
can have active children. Before replacing anyone settle overlapping work,
preserve useful changes and transfer original authority and open obligations.

## Replacing this local guidance

This producer adapts [Relay's role cards](https://github.com/jresearchsoftware/codex-relay/blob/aab3981e762ee5188041f4cc836076df5c1ed5cb/docs/codex/role-cards.md)
and [Native workflow](https://github.com/jresearchsoftware/codex-relay/blob/aab3981e762ee5188041f4cc836076df5c1ed5cb/docs/codex/native-workflow.md).
Relay's standing GitHub permissions, deployment targets, notifications and
infrastructure remain project-specific. This binding changes no exported
protocol or consumer. Before replacing it with a shared Skill, compare actual
assignment, correction, independent review and recovery in a reviewed adoption.
