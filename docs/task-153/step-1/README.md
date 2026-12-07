# VibeVM 1.0.15 producer qualification

[Task #153](https://github.com/jresearchsoftware/shared-governance/issues/153)
updates the producer toolchain from 1.0.13 to 1.0.15. The accepted comparison
revision is `d17349760d881bad43d7e50f313ef8e53920b797`.

## Release identity and platform coverage

The [official release](https://github.com/vibevm/vibevm/releases/tag/v1.0.15)
has release ID 471678890 and a mutable asset set. The Git tag and distribution
manifest both identify source commit `399df2babfabc586bfb1070aa972a7d6d78b81a6`.
The manifest, both Linux bootstraps and the GNU ZIP matched the SHA-256 values
in [the toolchain pin](../../../toolchain/vibevm.json). GitHub attestation
verification for the musl bootstrap identified the upstream distribution
workflow. The GNU ZIP passed its CRC test.

Linux x86_64 musl passed the runtime qualification below. On Debian with
glibc 2.36, the GNU 1.0.15 bootstrap fails at startup because it requires
`GLIBC_2.38` and also reports a weak `GLIBC_2.39` dependency. The verified GNU
1.0.13 bootstrap on the same host reports the weak dependency and exits zero.
The shared publisher CI and primary producer qualification use musl. GNU
on a newer glibc, Windows and macOS were outside runtime qualification.

## Installation, projection and recovery

| Probe | Observed result |
| --- | --- |
| XML boot regression and rollback | In a minimal workspace and a workspace created by `vibe init`, a statically linked Markdown package with an unresolved `#use` failed while compiling `STATIC.xml` under 1.0.13 and 1.0.15. Both preserved the complete fixture tree outside lifecycle journals. The previous 1.0.14 run accepted the same invalid directive as text. |
| Cold and repeat producer install | All four selected package versions, hashes and source identities matched the baseline. Lock changes concern the generator version, timestamp and staging registry path. Native install pruned historical slots in staging. Restoring those slots from Git preserved all 32 frozen histories, active boot and installed payloads. |
| Native checks and Relay Skill | Identical root results under 1.0.13 and 1.0.15, with zero errors and 35 existing warnings (32 retained slots and three member redirects). Member check reported zero findings. Skill listing, dry run, apply and idempotence exercised the portable receipt and local journal. |
| Source integrity and repair | Forced reinstall rejected source bytes that differed from the lock. Retained-slot offline reinstall and Git recovery passed. The source-free repair retained its existing specification-authority advisory. |
| Distribution and release | A disposable consumer passed cold and repeat install, local publisher idempotence, tag-drift detection, offline repair and Git rollback. JSON cleanup now needs explicit consent. The fixture supplies it for cleanup and reinstall, with the missing-slot failure still checked. |
| Export and Project Instructions | Release transition reports `changed=false`; Development Governance remains 12.5.2. The complete generated Project Instructions are byte-identical to the accepted baseline. |

The producer's [pinned-tool checks](../../authoring.md#source-and-pinned-tool-checks)
exercise these paths. The current case adds no package version bump or consumer
migration.
