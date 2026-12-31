# Native Codex Relay Skill

The project selects [published Relay Skill 13.0.0](https://github.com/jrs-vibevm/org.jresearch.ai.codex-relay/tree/3d64267e2f61033111cbd57f24575fb2b971952b)
under [#171](https://github.com/jresearchsoftware/shared-governance/issues/171).
Annotated tag `7225b673bda3afac5da4b1122ad502b5f4c3255b` peels to that
immutable distribution commit. Its receipt binds [Relay source 5ba1b96](https://github.com/jresearchsoftware/codex-relay/tree/5ba1b9651132285c4e692dcfe13623c94704e89c)
to payload digest `f2a5f178a3f6fa7497e8af44cca6916cf1c31083aba03f76f3bab473612b3435`.
The root lock selects that complete distribution and the exact authored
Development Governance 13.0.0 slot. The Skill's `>=12.1.0` requirement resolves
through this lock. All ten referenced protocol paths load from the selected slot.
The Skill's optional Task Handoff route is explicitly adopted here for shared
Native principles. The Skill and [local binding](native.md) implement that one
workflow. Independent Review remains a separately adopted methodology.

## Upgrade and reconcile roles

Work in a disposable copy using the [pinned VibeVM](../toolchain/vibevm.json)
and the [published installation procedure](../.agents/skills/codex-relay/references/installation.md).
Preserve the accepted lock, Skill and local roles in Git. Uninstall the old
owned Skill while its provider is still selected. Resolve and project the new
Skill, then use its bundled role installer in plan and apply modes. Use the
[native producer resolver](self-adoption.md#deliberate-authoring-and-native-materialization)
for the authored Shared root. Transfer only the selected outputs from staging and
retain previously committed frozen slots. Use the portable Skill receipt for
a fresh checkout's journal migration. Its inventory derives from the verified
VibeVM projection. The local journal's path is workspace-specific.

The six files under `.codex/agents` formerly redirected to local role sections.
They are now the six unmodified published Relay roles with the installer's ownership
receipt. The old files at `538725500e9561aeb867a87bc77f89aeef88ca7f` are neither
Relay's migration baseline nor the #366 kit. The ordinary installer refuses all
six conflicting names without overwriting them. Compare those six paths to that
accepted Git revision, preserve any edits, then set aside the six verified
predecessor files in staging and run ordinary installation. The local defaults,
target, evidence and publication policy remain in [AGENTS.md](../AGENTS.md) and
[the consumer binding](native.md). `.codex/config.toml` is consumer-owned.

```sh
python3 .agents/skills/codex-relay/scripts/roles.py install --project . --diff
python3 .agents/skills/codex-relay/scripts/roles.py install --project . --apply
python3 .agents/skills/codex-relay/scripts/roles.py status --project .
```

Clean projection and receipt verification establish exact files. Runtime discovery
requires a fresh supported session. Reuse the [Standard Debian runtime evidence](https://github.com/jresearchsoftware/codex-relay/issues/367#issuecomment-8179883982)
for the same published Relay delivery tree `9b06d572114a877b320aa8db0c7b8132fe1216e7`.
It observed all six role choices and actual Developer/independent Reviewer returns
in another consumer fixture with VibeVM 1.0.12. This project qualifies package
resolution and role projection with VibeVM 1.0.15. The earlier discovery proves
those role bytes in a supported environment. Child runtime model/effort was
unavailable. [Task #174](https://github.com/jresearchsoftware/shared-governance/issues/174)
requires fresh discovery of all six roles on this project's exact candidate,
with an actual Developer assignment and independent Reviewer return. After
integration verify the trusted root's revision and use a fresh session there
according to the local binding.

## Retained work and rollback

The [archived Relay 10.0.0 integration](https://github.com/jresearchsoftware/shared-governance/blob/538725500e9561aeb867a87bc77f89aeef88ca7f/docs/relay-skill.md)
retains the original package, compatibility, maintenance and older rollback
references. Restore a coherent accepted Git set for rollback, including manifest,
lock, boot, Skill and receipt, roles and receipt. Preserve original assignment
recovery and local edits. Changing the installed version leaves earlier authority
and outstanding effects bound to [their original terms](manual-task-handoff.md).

[Relay PR #415](https://github.com/jresearchsoftware/codex-relay/pull/415) was open
at `7f3a02430d5be5f98739f89a25e2b0a8f5d8b184` against the published source
`5ba1b9651132285c4e692dcfe13623c94704e89c`. The prior `7dece7d` candidate lacked
the published role delivery. The reconciled head has the same complete VPM source
tree `9b06d572114a877b320aa8db0c7b8132fe1216e7` as the published source, including
all six role files, installer and Shared dependency route. The Native Broker
changes under `deploy/native-github` are documentation for the retirement. The
candidate removes the Controller and Rust Reviewer machinery and both legacy
routing/publication-recovery workflow files in Relay. It adds a Native Project
Root refresh workflow. That workflow serves accepted-root maintenance, while
in-flight legacy publication still requires its original transport and authority.
This adoption uses the published package and current Native broker. Settle
retained effects before any separately authorized infrastructure withdrawal.
