#!/usr/bin/env python3
"""Offline integrity check for the producer's pinned Native graph and Skills."""
import hashlib
import json
from pathlib import Path
import tomllib

RELAY = "flow:org.jresearch.ai/codex-relay"
SHARED = "flow:org.jresearch.ai/development-governance"
DISPATCHER = "org.jresearch.ai/notification-dispatcher"
DISPATCHER_PIN = ("2.0.0", "88067cb7b5acec5f7a2cacf907c26e470a264e72",
                  "sha256:1a29c7eab8636daa0743ec08f26fa88792523686a048066835a6579002af0fb9")
DISPATCHER_PAYLOAD_HASH = "c6bbf481d78fcbd863c2d6fb28f9bc148acd4604a31c23a1af5c642dfd1af68d"
RELAY_VERSION = "13.0.0"
RELAY_PIN = (RELAY_VERSION, "3d64267e2f61033111cbd57f24575fb2b971952b",
             "sha256:1091000a884d95fd3eab83a7fd2e2b818383c7f21e16db674d0bf5a3fb9051d4")
RELAY_SOURCE = "5ba1b9651132285c4e692dcfe13623c94704e89c"
RELAY_DISTRIBUTION_HASH = "f2a5f178a3f6fa7497e8af44cca6916cf1c31083aba03f76f3bab473612b3435"
SHARED_REQUIREMENT = ">=12.1.0"
SLOT = f"vibevm/vibedeps/org.jresearch.ai.codex-relay/{RELAY_VERSION}"
ROLES = {"architect", "bigboss", "coordinator", "developer", "project_manager", "reviewer"}
LANDSCAPE = {
    "flow:org.jresearch.ai/landscape-model-guidance": (
        "1.1.0", "a810317f87fb4378be19edb04506444553f60148",
        "sha256:f7245df4142fe6d9651f1050edc493dfe0b7078e0075211e7190440ff04cbd5d"),
    "flow:org.jresearch.ai/landscape-subagents": (
        "1.1.0", "b3e9da5a10af2b258699e7d1667dc925d247ae8d",
        "sha256:4ea4a61964e63d2fc91a6aa2ae486e6edc8231823266f6feefb83de6b615f1ae"),
}


def require(condition, message):
    if not condition:
        raise ValueError("native Relay: " + message)


def read_files(directory):
    require(directory.is_dir() and not directory.is_symlink(), "missing ordinary directory " + str(directory))
    files = {}
    for path in directory.rglob("*"):
        require(not path.is_symlink(), "symlink " + str(path))
        if path.is_file():
            files[path.relative_to(directory).as_posix()] = path.read_bytes()
    return files


def hashes(files):
    return {name: hashlib.sha256(data).hexdigest() for name, data in sorted(files.items())}


def projected_skill(root, name, files):
    skill = {key.removeprefix("skill/"): data for key, data in files.items() if key.startswith("skill/")}
    require(read_files(root / ".agents/skills" / name) == skill, "projected Skill bytes " + name)
    receipt = tomllib.loads((root / ".agents/skills" / f".{name}.vibe-skill-receipt.toml").read_text())
    require(receipt == dict(schema=1, skill=name,
            file=[dict(path=k, sha256=v) for k, v in hashes(skill).items()]), "native projection receipt " + name)
    require(not (root / ".codex/skills" / name).exists(), "competing legacy project Skill " + name)
    return skill


def check(root, authored, vibe_hash):
    root = Path(root)
    manifest = tomllib.loads((root / "vibe.toml").read_text(encoding="utf-8"))
    requirements = manifest["requires"]["packages"]
    shared_version = tomllib.loads(authored["vibe.toml"].decode())["package"]["version"]
    pins = {RELAY: RELAY_PIN, SHARED: (shared_version, None, vibe_hash(authored)),
            DISPATCHER: DISPATCHER_PIN, **LANDSCAPE}
    require(set(requirements) == set(pins), "unexpected root graph")
    require(requirements[SHARED] == dict(version="=" + shared_version, link="dynamic"),
            "exact producer Shared root")
    require(requirements[DISPATCHER] == dict(version="=" + DISPATCHER_PIN[0]), "exact Dispatcher project root")
    root_dependencies = sorted(key + "@=" + version for key, (version, _, _) in pins.items())
    lock = tomllib.loads((root / "vibe.lock").read_text(encoding="utf-8"))
    require(lock["meta"]["schema_version"] == 7 and
            sorted(lock["meta"]["root_dependencies"]) == root_dependencies, "lock root identity")
    entries = lock["package"]
    require(len(entries) == len(pins), "expected unique locked packages without extra closure")
    payloads = {}
    for coordinate, (version, revision, content_hash) in pins.items():
        group, name = coordinate.removeprefix("flow:").split("/")
        producer_source = coordinate == SHARED
        local_source = producer_source or coordinate == DISPATCHER
        if not local_source:
            url = "https://github.com/jrs-vibevm/" + group + "." + name + ".git"
            require(requirements[coordinate] == dict(version="=" + version, link="dynamic",
                    git=url, rev=revision, auth="none"), "immutable source requirement " + name)
        selected = [e for e in entries if e.get("group") == group and e.get("name") == name]
        require(len(selected) == 1, "ambiguous lock " + name)
        if local_source:
            expected = dict(kind="flow", version=version, source_kind="registry", content_hash=content_hash)
            source_url = selected[0].get("source_url", "")
            source = f"vibevm/vibepacks/{group}/{name}/v{version}"
            require(source_url.startswith("file://") and source_url.endswith("/" + source)
                    and not {"source_ref", "resolved_commit"} & selected[0].keys(),
                    "in-tree registry source identity " + name)
        else:
            expected = dict(kind="flow", version=version, source_kind="git", source_url=url,
                            source_ref=revision, resolved_commit=revision, content_hash=content_hash)
        require(all(selected[0].get(k) == v for k, v in expected.items()), "locked source " + name)
        if coordinate == RELAY:
            require(selected[0].get("dependencies") == [SHARED.removeprefix("flow:") + "@=" + shared_version],
                    "Relay dependency must bind to the root-selected Shared slot")
        directory = root / "vibevm/vibedeps" / (group + "." + name) / version
        files = read_files(directory)
        marker = tomllib.loads(files.pop(".vibe-slot.toml").decode())
        require(vibe_hash(files) == content_hash, "package bytes " + name)
        require(marker == dict(schema=1, source_hash=content_hash, spec_format="mixed",
                file=[dict(path=k, sha256=v) for k, v in hashes(files).items()]), "slot receipt " + name)
        if producer_source:
            # Local projection is bound to the exact authored Git export by the caller.
            # It has no release-only distribution receipt or invented public revision.
            require(files == authored, "local Shared payload differs from authored governance")
            payloads[name] = files
        else:
            distribution = json.loads(files["DISTRIBUTION.json"])
            payload = {k: v for k, v in files.items() if k != "DISTRIBUTION.json"}
            require(distribution["sha256"] == hashes(payload), "distribution inventory " + name)
            require(distribution["payload_sha256"] == hashlib.sha256(json.dumps(hashes(payload),
                    sort_keys=True, separators=(",", ":")).encode()).hexdigest(), "distribution digest " + name)
            require(distribution["package"] == group + "/" + name and distribution["version"] == version,
                    "distribution identity " + name)
            if coordinate == RELAY:
                require(distribution["source_revision"] == RELAY_SOURCE
                        and distribution["payload_sha256"] == RELAY_DISTRIBUTION_HASH,
                        "pinned Relay distribution identity")
            if coordinate == DISPATCHER:
                require(files == read_files(root / source)
                        and not selected[0].get("dependencies"),
                        "Dispatcher slot differs from dependency-free registry export")
                require(distribution["source_revision"] == revision
                        and distribution["source_path"] == "packages/notification-dispatcher"
                        and distribution["payload_sha256"] == DISPATCHER_PAYLOAD_HASH,
                        "frozen Dispatcher export identity")
            if coordinate in LANDSCAPE:
                package = tomllib.loads(files["vibe.toml"].decode())
                require(set(package) == {"package", "boot_snippet"} and
                        package["package"]["frozen"] is True and
                        package["package"]["version"] == version and
                        package["package"]["group"] == group and package["package"]["name"] == name,
                        "passive frozen identity " + name)
            payloads[name] = payload
    shared = payloads["development-governance"]
    require(shared == authored, "Shared payload differs from authored governance")
    relay = payloads["codex-relay"]
    relay_manifest = tomllib.loads(relay["vibe.toml"].decode())
    require(relay_manifest["requires"]["packages"] == {SHARED.removeprefix("flow:"): SHARED_REQUIREMENT},
            "Relay's declared Shared requirement")
    skill = projected_skill(root, "codex-relay", relay)
    dispatcher = projected_skill(root, "notification-dispatcher", payloads["notification-dispatcher"])
    for path in ("scripts/dispatcher.js", "scripts/session.js"):
        require(hashlib.sha256(dispatcher[path]).hexdigest().upper().encode() in dispatcher["SKILL.md"],
                "selected Dispatcher runtime digest " + path)
    provenance = json.loads(skill["PROVENANCE.json"])
    require(provenance["version"] == RELAY_VERSION and provenance["protocol_source"] == "consumer-vibe-lock"
            and provenance["delivery_form"] == "vpm" and provenance["shared_requirement"] == SHARED_REQUIREMENT,
            "native Skill provenance")
    protocols = [line.removeprefix("- `").removesuffix("`")
                 for line in skill["references/shared-protocols.md"].decode().splitlines()
                 if line.startswith("- `vibevm/vibespecs/protocols/")]
    require(len(protocols) == len(set(protocols)) == 10 and all(path in shared for path in protocols),
            "Relay protocols must all resolve in the root-selected Shared slot")
    require(provenance["files"] == hashes({k: v for k, v in skill.items() if k != "PROVENANCE.json"}),
            "Skill provenance inventory")
    roles = {f".codex/agents/{name}.toml": skill[f"roles/{name}.toml"] for name in sorted(ROLES)}
    for path, data in roles.items():
        target = root / path
        require(not target.is_symlink() and target.read_bytes() == data, "projected role " + path)
    role_receipt = root / ".codex/.codex-relay-roles.json"
    require(not role_receipt.is_symlink() and json.loads(role_receipt.read_bytes()) == {
        "schema": 1, "package": RELAY.removeprefix("flow:"), "version": RELAY_VERSION,
        "files": hashes(roles)}, "native role ownership receipt")
    return {"version": RELAY_VERSION, "shared_version": shared_version, "files": len(skill)}
