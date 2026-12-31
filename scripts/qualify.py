#!/usr/bin/env python3
"""Check the frozen flow and pinned active protocol without VibeVM or network access."""
import argparse
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import tempfile
import tomllib
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LEGACY_SOURCE = "538725500e9561aeb867a87bc77f89aeef88ca7f"
LEGACY_EVIDENCE = re.compile(r"docs/task-[0-9]+/")
MARKERS = re.compile(rb"github_pat_[A-Za-z0-9_]{30,}|gh[pousr]_[A-Za-z0-9_]{20,}|"
                     rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|"
                     rb"AKIA[0-9A-Z]{16}|sk-(?:proj-)?[A-Za-z0-9_-]{40,}")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(export_ref=None):
    tracked = [Path(name) for name in subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0") if name]
    require(tracked, "no tracked candidate files; stage intended additions")
    legacy_paths = set(subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", LEGACY_SOURCE], cwd=ROOT, text=True).splitlines())
    links = 0
    historical_links = 0
    for relative in tracked:
        path = ROOT / relative
        require(path.is_file() and not path.is_symlink(), str(relative) + ": non-regular file")
        data = path.read_bytes()
        require(not MARKERS.search(data), str(relative) + ": credential marker")
        text = data.decode("utf-8")
        if path.suffix == ".json":
            json.loads(text)
        if path.suffix == ".toml":
            tomllib.loads(text)
        if path.suffix != ".md":
            continue
        prose = re.sub(r"^```[^\n]*\n.*?^```\s*$", "", text, flags=re.M | re.S)
        for target in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", prose):
            url = urlsplit(target.strip("<>"))
            if url.scheme or url.netloc:
                continue
            links += 1
            resolved = (path.parent / unquote(url.path)).resolve() if url.path else path
            require(resolved.is_relative_to(ROOT), f"{relative}: local link escapes checkout")
            if not resolved.exists():
                name = relative.as_posix()
                legacy_evidence = (LEGACY_EVIDENCE.match(name) and name in legacy_paths and
                                   data == subprocess.check_output(
                                       ["git", "show", f"{LEGACY_SOURCE}:{name}"], cwd=ROOT))
                require(legacy_evidence and resolved.relative_to(ROOT).as_posix() in legacy_paths,
                        f"{relative}: broken local link to {target}")
                historical_links += 1
    workspace = tomllib.loads((ROOT / "vibe.toml").read_text(encoding="utf-8"))
    require(set(workspace) == {"workspace", "project", "requires"}, "root must remain a bounded native producer workspace")
    members = workspace["workspace"]["members"]
    require(len(members) == 1, "authoring has one bounded governance package")
    member = ROOT / members[0]
    require(member.resolve().is_relative_to(ROOT), "member must remain inside the source")
    spec = importlib.util.spec_from_file_location("preparation", ROOT / "scripts/prepare-distribution.py")
    preparation = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(preparation)
    require(members == [preparation.PACKAGE], "authoring member differs from the current package coordinate")
    payload = {}
    for path in member.rglob("*"):
        require(not path.is_symlink(), "package must contain ordinary passive text only")
        if path.is_file():
            relative = path.relative_to(member).as_posix()
            if relative not in preparation.SOURCE_ARTIFACTS and relative != "vibevm/vibespecs/boot/.vibe-boot-artifacts.lock":
                payload[relative] = path.read_bytes()
    preparation.validate_payload(payload, (ROOT / "LICENSE").read_bytes())
    pin = json.loads((ROOT / "toolchain/vibevm.json").read_text(encoding="utf-8"))
    require(pin["version"] == "1.0.15" and pin["source_revision"] == "399df2babfabc586bfb1070aa972a7d6d78b81a6", "qualified VibeVM pin changed")
    spec = importlib.util.spec_from_file_location("projection", ROOT / "scripts/project-protocol.py")
    projection = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(projection)
    protocol, license_bytes, expected = projection.snapshot()
    require((ROOT / "LICENSE").read_bytes() == license_bytes, "active protocol license differs")
    for obsolete in (ROOT / ".agents/skills/proportional-controls",
                     ROOT / ".agents/skills/.proportional-controls.vibe-skill-receipt.toml",
                     ROOT / ".agents/protocols/proportional-controls.md",
                     ROOT / ".agents/proportional-controls-source.json"):
        require(not obsolete.exists() and not obsolete.is_symlink(), "removed native Skill/receipt remains")
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    require("scripts/self-adopt.py" not in agents and all(name + ".md" in agents for name in
            ("proportional-controls", "requirement-authority", "package-versioning", "task-handoff")),
            "human AGENTS route is missing")
    # Qualify retained first-release semantics, not equality of later authoring
    # to an old release. Task 19 admits later source/version changes; semantic
    # coverage and the existing release checks govern those candidates.
    frozen = preparation.HISTORICAL_PACKAGE
    require(preparation.git("show", "3fa243b83a630ccd4973114e5cad12e1351d1558:" +
                            frozen + "/" + preparation.PROTOCOL) == protocol,
            "first-release protocol differs from accepted semantics")
    # Frozen historical package bytes stay unchanged.
    require(not preparation.git("diff", "3fa243b83a630ccd4973114e5cad12e1351d1558", "--", frozen),
            "frozen 0.1.0 source must remain unchanged")
    if export_ref:
        revision = preparation.git("rev-parse", "--verify", export_ref + "^{commit}").decode().strip()
        with tempfile.TemporaryDirectory(prefix="shared-governance-flow-") as temporary:
            target = Path(temporary) / "package"
            preparation.prepare(revision, target)
            preparation.verify(revision, target)
            exported, _ = preparation.snapshot(revision)
            exported.pop(preparation.RECEIPT)
            require(exported == payload, "exact-commit flow export differs from candidate bytes")
        receipt = preparation.verify_producer(revision)
    else:
        revision = preparation.git("rev-parse", "HEAD").decode().strip()
        receipt = preparation.verify_producer(revision)
    relay = workspace["requires"]["packages"].get("flow:org.jresearch.ai/codex-relay")
    return {"qualification": "PASS", "tracked_files": len(tracked), "local_links": links, "historical_links": historical_links,
            "secret_scan": "bounded markers PASS", "active_protocol": "PASS",
            "native_projection_source": receipt["source_revision"],
            "native_skill": "codex-relay " + relay["version"].removeprefix("=") if relay else "absent",
            "project_dispatcher": workspace["requires"]["packages"].get(
                "org.jresearch.ai/notification-dispatcher", {}).get("version", "absent").removeprefix("="),
            "flow_export": "PASS" if export_ref else "not requested"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export-ref", help="also compare exact-commit flow export with candidate bytes")
    args = parser.parse_args()
    try:
        result = check(args.export_ref)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, "Qualification failed: " + str(error) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
