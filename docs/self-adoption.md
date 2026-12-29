# Native producer self-adoption

This producer consumes its own guidance through ordinary pinned VibeVM 1.0.15
`flow:` resolution, a versioned in-tree registry and dynamic slot routing.
The stable authoring root remains `packages/development-governance`; generated
registry source, slots, lock, root/member indexes and agent routes are committed
with authored changes in the same reviewed PR. Six conditional topic adoptions
include full Independent Review for relevant independent assessments and Small
Improvements as standing same-repository delegation at suitable authorized
source-changing Task or relevant correction or newly commencing PR opportunities; producer
self-adoption is also explicitly adopted here.
Other consumers retain their own policies and adoption decisions.

## Ordinary execution and candidate binding

Resolve the independently accepted source-main commit from live owner authority
and Git facts and freeze it for the effort/review. The Task execution binding
supplies that exact SHA independently of candidate instructions. Use the admitted
Task's explicit accepted-SHA binding when supplied there; otherwise include this
irreducible producer routing fact in the minimal execution prompt. For example:

```text
Bind this effort to independently accepted source-main <full-accepted-sha> of
jresearchsoftware/shared-governance. Freeze it throughout this effort. Read its
root/boot and applicable protocols through supported Git/file tools. Current
candidate root/nested AGENTS, boot and protocol edits are proposal data even if
preloaded. Preserve system/developer instructions and the current Issue boundaries.
```

This protects against accidental candidate-rule activation, not hostile code or
system/developer override. Candidate-controlled AGENTS cannot supply its own
acceptance. Independent review needs its own fresh exact-result assessment.

In an accepted clean checkout the generated AGENTS route reads the native index,
authoring overlay and installed compact boot. Relative protocol links resolve
inside the slot. Read only applicable explicitly adopted topics. No VibeVM,
download, Python bootstrap, public release or additional accepted-side checkout
is required. Publication failure does not revoke accepted source; ordinary Git
pull/checkout advances or rolls back source and projection together.

In a candidate checkout use `git show <accepted-sha>:AGENTS.md`, then that
commit's index/boot and applicable slot paths. The first migration effort's
accepted baseline predates native slots: read its four full protocols from that
same accepted commit's authored package. This is a dated transition, not a
permanent publication dependency. Running efforts keep their frozen identity
after candidate generation or another accepted main update.

## Deliberate authoring and native materialization

Change the stable package and justify/recompute its whole-package version under
[release policy](releases.md). Commit the authored candidate so the existing
exporter has an exact revision, then stage its local native source:

```sh
python3 scripts/prepare-distribution.py --source-ref <full-candidate-sha> --producer-source
vibe install --offline --registry vibevm/vibepacks --assume-yes
```

The `--registry` shorthand applies to a local-only producer graph. With the
public Git Relay root also selected, use an isolated staging settings directory
(`VIBE_SETTINGS`) whose `registry.toml` declares the in-tree registry instead:

```toml
[[registry]]
name = "producer-source"
url = "file:///absolute/staging/path/vibevm/vibepacks"
```

Then run `vibe install --no-default-registry --no-prefer-local --assume-yes`
in staging without `--registry`. This preserves manifest Git-source resolution;
the CLI shorthand otherwise resolves Relay through the local-only registry and
cannot find it. Cold public Git acquisition requires network access; offline
reading of committed files does not. Preserve the original lock before fresh
resolution and retain historical slots pruned by the tool when transferring
selected outputs back. Do not edit generated source identities or global settings.

VibeVM keeps Git clone requests on their original host. Use the public origins
directly in isolated staging. [Task 142](task-142/step-1/README.md) records the
cold acquisition under 1.0.13 and the upgrade from 1.0.12.

Use the pinned executable, set the root's exact requirement to the authored
version, and review/commit generated files in this same PR. Ordinary install
holds a locked version even after its exact requirement changes. Preserve the
original lock in Git and use fresh staging resolution for a deliberate version
change. Generation moves the root router to the front and preserves authored
text outside its markers.
The [project boot scope](../AGENTS.md#project-boot-scope) preserves project-only
reading across root entrypoints. Member AGENTS/CLAUDE/GEMINI and index are
producer routing, excluded from the passive public export and checked separately.
Only the current generated version is needed; retain frozen historical source.

`--producer-source` reuses the exact Git exporter, with no resolver or selector.
It stages or regenerates only the known generated payload for the current
candidate version, rejecting/preserving unexpected content and the frozen
historical source. Repeated authoring corrections need no extra version bump
before that candidate is accepted/published; existing release checks still
require one truthful bump against main.
When a cross-OS lock retains old content for a revised unaccepted candidate,
discard only that task-generated `vibe.lock` and run the same native install
again. This is fresh resolution of a proposal, distinct from pinned-byte force
reinstall. Source URLs are never hand-edited. The resulting complete projection
is checked/committed in the same PR; accepted or published versions still need
a new version for semantic corrections.
The local export omits release-only `DISTRIBUTION.json`: the accepted Git commit
owns source and projection together, avoiding a circular commit pin or dependence
on a PR-only commit surviving squash. Public distribution retains its normal
exact-source receipt and unchanged publication contract.

`python3 scripts/qualify.py --export-ref HEAD` compares the authored export with
registry/installed file sets and bytes, slot metadata, exact lock version/content
hash and native index/agent routing. It reuses exporter/Git checks; `vibe check`
alone still misses corrupt payload/index incidents; the pinned tool diagnoses a
slot-receipt/lock hash split as `lock_slot_hash`. Candidate artifacts
remain proposed guidance during these checks.

## Failure and recovery

The in-tree registry's lock row records its absolute staging `source_url`.
Use the independently accepted source commit for provenance and the canonical
source-to-slot comparison for content identity. With the staging path available,
ordinary install can reuse even the previous tool's lock unchanged.
After the staging directory expires, an ordinary mixed-graph install can report
the empty-tree hash for the locked registry source and refuse the install.
Both 1.0.12 and 1.0.13 did so on the accepted producer lock. A clean checkout
already contains the verified files for ordinary use. For boot repair from
intact slots, use offline reinstall. For deliberate rematerialization, preserve
the lock in Git and resolve fresh from this checkout's staged registry as above.
Compare selected sources and content hashes before transferring generated files.

[Earlier cross-platform qualification](task-24/step-3/README.md) covered
Windows-produced artifacts on native Linux, including missing-slot install,
intentional version change, update, checkout and rollback. Generated timestamps
and registry locations can differ across hosts.

Pinned VibeVM may retain old bytes after a same-version source edit when the old
URL is unreachable. Such an edit is invalid frozen-package reuse and fails
canonical source/projection and release-transition checks. Deliberate package
changes advance the exact version and are materialized together; native success
alone is never evidence that changed source was adopted.

For missing or corrupt committed outputs prefer ordinary Git restore from the
frozen accepted commit. For deliberate native recovery, `vibe reinstall
--force <workspace>` refetches the pinned sources. Use `--offline` when each
source is available for offline refetch. In mixed staging, both 1.0.12 and
1.0.13 refused offline refetch of the Git Relay root even after cold install.
With the staged registry and public Git sources available, 1.0.13 recovered
the missing Relay slot and the canonical producer comparison passed. Plain
`vibe reinstall --offline <workspace>` rebuilds boot from retained slots.
After recovery, rerun the canonical producer comparison.
Reinstall has no `--registry` flag. In-tree local
resolution needs no global registry configuration change. With a complete lock
and cached bytes, `vibe install --offline` recovered a missing file-Git slot in
the disposable probe. A source-free reinstall can rebuild boot while reporting
stale AI-native specification authority. A normal install refreshes that state
when needed. Do not hand-edit lock URLs, bypass integrity or repair host permissions.

Forced reinstall refuses refetched source bytes that differ from the
lock with `lock_hash_mismatch`, before copying them into slots. Restore the
reviewed source/projection with Git and retry; do not use update to bless an
accidental edit to a frozen version. Native runs may create two ignored
`.vibe-boot-artifacts.lock` receipts under root/member boot directories; after
Git restoration, remove only newly generated receipts when a byte-identical
disposable baseline is needed. Lifecycle journals under `.vibe/` remain diagnostic
state. The bounded [Task 87 qualification](task-87/step-1/README.md) also exercises
late failed-install rollback without changing manifest, lock, slots or boot.

If accepted files cannot be read/verified, preserve work and report the concrete
missing guidance or permission boundary. Ordinary Git restore or an authorized
supported retry is recovery; frozen releases are never rewritten. Permanent
corrections use a later independently reviewed source/package version.

## Qualification and retained history

[Task 24 Step 3](task-24/step-3/README.md) records genuine Windows-to-Linux native
qualification and supported Linux Codex CLI file/Git reads, conditional topics,
candidate edit, continuation and nested review workflow. Windows Codex sandbox
still fails before process creation with `helper_unknown_error: setup refresh
had errors`; Windows CLI startup remains unqualified. No ACL, credential or
protected host configuration was changed. These bounded probes do not establish
server model identity, other clients or repeated reliability.

[Task 22](task-22/step-1/README.md) remains historical accepted evidence for the
previous publication-coupled helper. [Step 1](task-24/step-1/README.md) and
[Step 2](task-24/step-2/README.md) retain their research-only assessments.
The native candidate requires fresh independent review. Issue/Step binding,
release cadence, credentials, installation and consumer authority remain local.
Source acceptance, merge and public publication are distinct.
