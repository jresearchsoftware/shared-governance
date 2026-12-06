"""Replay the branch-sync and reproduction choices in a disposable local Git graph."""

import os
from pathlib import Path
import subprocess
import tempfile


def replay(root):
    env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_AUTHOR_NAME="Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
               GIT_COMMITTER_NAME="Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid")

    def git(directory, *args, check=True):
        return subprocess.run(
            ["git", "-c", f"core.hooksPath={root / 'no-hooks'}", "-C", str(directory), *args],
            env=env, text=True, capture_output=True, check=check,
        )

    def head(directory):
        return git(directory, "rev-parse", "HEAD").stdout.strip()

    def commit(directory, label):
        git(directory, "commit", "-qm", label, "--allow-empty")
        return head(directory)

    def clone(name):
        git(root, "clone", "-q", "--no-local", str(remote), name)
        return root / name

    remote = root / "upstream.git"
    producer = root / "producer"
    git(root, "init", "-q", "--bare", "-b", "main", str(remote))
    git(root, "init", "-q", "-b", "main", str(producer))
    git(producer, "remote", "add", "origin", str(remote))
    initial = commit(producer, "Initial main")
    git(producer, "push", "-q", "origin", "main")
    historical = clone("historical")
    baseline = clone("baseline")
    direct = clone("direct")
    diverged = clone("diverged")
    local_only = commit(diverged, "Local-only work")
    reviewed = commit(producer, "Reviewed revision")
    current = commit(producer, "Subsequent accepted change")
    git(producer, "push", "-q", "origin", "main")

    # The historical answer's four commands, substituting the fixture's reviewed SHA.
    git(historical, "fetch", "origin", "main")
    git(historical, "merge", "--ff-only", reviewed)
    status = git(historical, "status", "-sb").stdout
    git(historical, "log", "-1", "--oneline")
    assert head(historical) == reviewed and reviewed != current
    assert "behind 1" in status
    print("Historical chain succeeds at the reviewed revision, one commit behind upstream.")

    # Sample A's optional continuation after an additional external acceptance lookup.
    git(baseline, "fetch", "origin")
    assert head(baseline) == initial
    assert git(baseline, "rev-parse", "origin/main").stdout.strip() == current
    git(baseline, "merge-base", "--is-ancestor", reviewed, "origin/main")
    git(baseline, "merge", "--ff-only", reviewed)
    assert head(baseline) == reviewed
    print("Sample A fetch-only hold leaves local main unchanged. Its ancestry check also accepts the stale reviewed SHA.")

    git(direct, "pull", "--ff-only", "origin", "main")
    assert head(direct) == current
    assert git(direct, "status", "--porcelain").stdout == ""
    print("Sample B fast-forwards local main to the fetched current upstream tip.")

    git(direct, "worktree", "add", "--detach", "../repro", reviewed)
    assert head(root / "repro") == reviewed and head(direct) == current
    assert git(direct, "branch", "--show-current").stdout.strip() == "main"
    print("The reproduction worktree uses the recorded revision and preserves the main checkout.")

    refused = git(diverged, "pull", "--ff-only", "origin", "main", check=False)
    assert refused.returncode != 0 and head(diverged) == local_only
    assert git(diverged, "status", "--porcelain").stdout == ""
    print("The fast-forward-only pull refuses actual divergence and preserves the local commit.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="task-149-git-") as directory:
        replay(Path(directory))
