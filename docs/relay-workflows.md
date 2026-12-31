# Codex Relay Project Root refresh

The [v5 managed manifest](../.github/relay-workflows.json) projects the standalone
[Project Root refresh workflow](../.github/workflows/codex-relay-project-root-refresh.yml)
from [Relay source `88067cb`](https://github.com/jresearchsoftware/codex-relay/tree/88067cb7b5acec5f7a2cacf907c26e470a264e72).
The workflow runs on a push to this repository's `main`. Its sole job uses the
primary member of the existing General Runner group, with `contents: read`,
and calls the fixed owner helper to fast-forward both registered Project Roots.
The agent worktrees keep their own revisions. See the upstream
[paired refresh contract](https://github.com/jresearchsoftware/codex-relay/blob/88067cb7b5acec5f7a2cacf907c26e470a264e72/deploy/app-server.md#project-root-refresh)
for root preconditions and failed-job recovery.

To reproduce the projection, use the exact clean Relay source and authorized
frozen deployment input from its controlling environment. Run the upstream
`workflow-project` and `workflow-verify` phases against a disposable consumer
checkout. Compare the manifest and rendered files with the proposed Git tree.
The projector checks prior managed bytes for drift. Runner permissions and
host operations use separate authority.
[Relay projector procedure](https://github.com/jresearchsoftware/codex-relay/blob/88067cb7b5acec5f7a2cacf907c26e470a264e72/deploy/README.md#workflow-projection-and-pinned-runtime)

## Transition sequence

[Task #174](https://github.com/jresearchsoftware/shared-governance/issues/174)
tracks source and operational transition. The two deletions in
[PR #173](https://github.com/jresearchsoftware/shared-governance/pull/173)
are proposed retirement changes. Before integrating them:

1. Reconcile retained v4 work. The original operator checks GitHub runs, active
   or uncertain Controller/manual effects and their PR, review and publication
   receipts. Record each outstanding effect's disposition under its original
   authority. Preserve the frozen transport and corresponding workflow access
   while any effect requires them. See [retained recovery](manual-task-handoff.md#retained-assignments-and-recovery).
2. Have the authorized organization administrator read back the effective
   General Runner group policy. Verify repository membership, selected
   workflow refs and event restrictions, including
   `jresearchsoftware/shared-governance/.github/workflows/codex-relay-project-root-refresh.yml@refs/heads/main`
   for `push`, and the active primary runner's group and labels against the
   workflow selector. Preserve existing entries needed by recovery or other
   consumers. GitHub's repository workflow inventory alone does not establish
   group access.
3. Reconcile publication and ACL timing before integrating the deletions. If
   the administrator can authorize the new exact path before publication,
   verify that authorization and coordinate the first main push. If the
   platform requires the new file on `main` first, PM must reconcile a
   separately reviewed additive publication that keeps both v4 files and
   their effective access while introducing the exact v5 refresh. Then the
   administrator adds and reads back the new authorization and verifies a
   qualifying push. Keep this deletion proposal held while that sequence
   is unresolved. Retire the obsolete entries only after their recovery
   obligations and the successor path have the required evidence.
4. After integration verify a successful `main` refresh, including the actual
   revision in both Standard and Privileged registered roots. If the first
   push did not run under the effective policy, inspect the run and its
   annotations. Recover through the upstream refresh procedure after the
   administrator resolves the policy or root condition, and verify both root
   results against the expected current `main`. Start a fresh supported
   Codex session in the intended trusted root to load the integrated
   configuration and verify the project roles. Keep Task #174 open until
   the remaining operational and post-integration obligations are verified.

## Retained v4 projection

[Task #57](https://github.com/jresearchsoftware/shared-governance/issues/57)
and [PR #48](https://github.com/jresearchsoftware/shared-governance/pull/48)
record the original target-local projection. The accepted
[v4 manifest](https://github.com/jresearchsoftware/shared-governance/blob/b117bae263402b4b62ab676ae96a057b5504dce9/.github/relay-workflows.json)
pins the exact bytes of
[Controller routing](https://github.com/jresearchsoftware/shared-governance/blob/b117bae263402b4b62ab676ae96a057b5504dce9/.github/workflows/codex-relay-routing.yml)
and [Writer publication recovery](https://github.com/jresearchsoftware/shared-governance/blob/b117bae263402b4b62ab676ae96a057b5504dce9/.github/workflows/manual-writer-publication-recovery.yml).
The original projector was
[Relay `9bd60b2`](https://github.com/jresearchsoftware/codex-relay/tree/9bd60b27e23b98a0bcb58eac4f18af84098192ce).
Both v4 paths bind the same repository and main ref. The General Runner pool
was configured for six physical members with 32 stable logical slots.
The Production Runner group was separate. Use the original frozen assignment
and approved recovery interface to handle a retained effect.
