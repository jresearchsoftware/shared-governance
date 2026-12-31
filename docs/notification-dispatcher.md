# Project Notification Dispatcher

This repository selects Notification Dispatcher 2.0.0 from the reviewed
[frozen Relay source](https://github.com/jresearchsoftware/codex-relay/tree/88067cb7b5acec5f7a2cacf907c26e470a264e72/packages/notification-dispatcher).
The [in-tree registry export](../vibevm/vibepacks/org.jresearch.ai/notification-dispatcher/v2.0.0/DISTRIBUTION.json)
records the source revision, exact file inventory and payload digest. The
registry is a local copy of the frozen `tree-v1` export, made with the
[accepted Shared Publisher](https://github.com/jresearchsoftware/shared-governance/tree/7c83caaf9157d4cecac145477177203871205128/tooling/vibe-publisher)
through the [Relay export procedure](https://github.com/jresearchsoftware/codex-relay/blob/88067cb7b5acec5f7a2cacf907c26e470a264e72/scripts/qualify-notification-dispatcher.py).
The receipt records the export. Follow the
[upstream installation contract](https://github.com/jresearchsoftware/codex-relay/blob/88067cb7b5acec5f7a2cacf907c26e470a264e72/packages/notification-dispatcher/skill/references/installation.md).

## Select the project copy

A normal checkout contains the reviewed lock, slot, projection and portable
ownership receipt. Explicitly open `<checkout>/.agents/skills/notification-dispatcher/SKILL.md`
and verify version 2.0.0, the actual project path and both sibling runtime
digests before loading. Follow the selected Skill's exact loader. Its
`scripts/dispatcher.js` SHA-256 is
`d6f4249adc0fd9517de8ba1bb1dd93cc927347f8b2462cf93dbcec2eeb32b8f7` and
`scripts/session.js` SHA-256 is
`da1991ac243606da3265d4079713e043f44d6fcaa7c5278c6bf978a701705e43`.

When a personal installation also exists, select by full path, never by
same-name discovery. Reconcile outstanding watches and uncertain sends through
the original authorized records before switching between copies. Clear the
selected Skill's cached code as documented upstream, then load both verified
siblings from the newly selected directory. Any live use requires specific
authority for the sender, recipient and purpose.

## Reproduce the projection

Use the repository's [VibeVM 1.0.15 pin](../toolchain/vibevm.json). For
a new native project journal from committed state, use a checkout with the
tracked slot and portable receipt present. From its root:

```sh
vibe --offline --json skill list
vibe --offline --json skill install --skill notification-dispatcher --agent codex --scope project --dry-run
vibe --offline --json skill install --skill notification-dispatcher --agent codex --scope project --yes
```

Check the reported project scope and full path, then repeat installation
there to verify an unchanged projection. VibeVM migrates the portable
receipt into its ignored workspace-specific journal. Keep the portable
receipt in Git for fresh checkouts. Unresolved references to
`packages/notification-dispatcher/` in VibeVM's Skill-install report belong
to the upstream Relay development section. Those commands run only in Relay's
source tree. The project loader uses the installed siblings above.

For cold rematerialization use the
[producer mixed-graph procedure](self-adoption.md#deliberate-authoring-and-native-materialization).
Its isolated registry points to this checkout's own `vibevm/vibepacks`, which
contains the frozen Dispatcher export and the authored Shared source.
Resolve from a fresh staging lock when the recorded local source path has
expired. Compare the package lock hash, slot inventory and project
projection, retaining historical slots and the committed portable receipts.
An older accepted checkout that lacks this Skill is a Git rollback of the
source-controlled selection. A running session requires separate reconciliation
and selection under the upstream rollback procedure.
