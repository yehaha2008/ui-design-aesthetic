#!/usr/bin/env python3
"""Atomically sync the local ui-design-aesthetic plugin to GitHub via gh api.

Uses Antigravity's connected GitHub plugin launcher so no Chrome session,
SSH key, or raw token handling is required. Supports text and binary files
(including .png / .jpg / .webp reference screenshots).
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__"}
SKIP_FILES = {".DS_Store"}
SKIP_SUFFIXES = {".pyc"}


def find_gh() -> str:
    in_agy = bool(os.environ.get("ANTIGRAVITY_AGENT") or os.environ.get("ANTIGRAVITY_PLUGIN_SHIM_DIR"))
    launcher = Path.home() / ".gemini/config/plugins/github/skills/github/scripts/gh"
    if in_agy and launcher.exists() and os.access(launcher, os.X_OK):
        return str(launcher)
    system_gh = shutil.which("gh")
    if system_gh:
        return system_gh
    if launcher.exists() and os.access(launcher, os.X_OK):
        return str(launcher)
    sys.exit(
        "ERROR: gh CLI not found. Inside Antigravity, sign in to the GitHub plugin; "
        "in external terminals / Gemini CLI, run `brew install gh && gh auth login`."
    )


def gh_api(gh: str, endpoint: str, method: str = "GET", payload: dict | None = None) -> dict:
    cmd = [gh, "api", "-X", method, endpoint]
    input_str = None
    if payload is not None:
        cmd.extend(["-H", "Content-Type: application/json", "--input", "-"])
        input_str = json.dumps(payload)
    res = subprocess.run(cmd, input=input_str, text=True, capture_output=True)
    if res.returncode != 0:
        sys.stderr.write(f"gh api {method} {endpoint} failed (exit {res.returncode}):\n{res.stderr}\n")
        sys.exit(res.returncode)
    return json.loads(res.stdout) if res.stdout.strip() else {}


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def collect_local_files(root: Path) -> list[tuple[str, Path, bytes, str, str]]:
    items = []
    for path in sorted(root.rglob("*")):
        if path.is_dir():
            continue
        rel = path.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.name in SKIP_FILES or path.suffix in SKIP_SUFFIXES:
            continue
        data = path.read_bytes()
        mode = "100755" if os.access(path, os.X_OK) else "100644"
        items.append((rel.as_posix(), path, data, git_blob_sha(data), mode))
    return items


def main() -> None:
    default_dir = Path(__file__).resolve().parents[3]
    parser = argparse.ArgumentParser(description="Atomically sync plugin directory to GitHub via gh api")
    parser.add_argument("--repo", default="yehaha2008/ui-design-aesthetic", help="owner/repo")
    parser.add_argument("--branch", default="main", help="target branch")
    parser.add_argument("--dir", type=Path, default=default_dir, help="local plugin root directory")
    parser.add_argument("-m", "--message", default="chore: sync ui-design-aesthetic plugin", help="commit message")
    parser.add_argument("--dry-run", action="store_true", help="list pending changes without pushing")
    args = parser.parse_args()

    root = args.dir.expanduser().resolve()
    if not root.is_dir():
        sys.exit(f"ERROR: directory does not exist: {root}")

    gh = find_gh()

    ref = gh_api(gh, f"repos/{args.repo}/git/ref/heads/{args.branch}")
    head_sha = ref["object"]["sha"]
    commit = gh_api(gh, f"repos/{args.repo}/git/commits/{head_sha}")
    base_tree_sha = commit["tree"]["sha"]
    tree_resp = gh_api(gh, f"repos/{args.repo}/git/trees/{base_tree_sha}?recursive=1")

    remote_blobs = {
        entry["path"]: (entry["sha"], entry["mode"])
        for entry in tree_resp.get("tree", [])
        if entry.get("type") == "blob"
    }

    local_files = collect_local_files(root)
    pending = []
    for rel_path, path, data, sha, mode in local_files:
        remote = remote_blobs.get(rel_path)
        if remote is None:
            pending.append(("ADD", rel_path, data, sha, mode))
        elif remote[0] != sha or remote[1] != mode:
            pending.append(("MOD", rel_path, data, sha, mode))

    if not pending:
        print(f"Already up to date with {args.repo}@{args.branch}.")
        return

    print(f"Pending changes for {args.repo}@{args.branch} ({len(pending)} file(s)):")
    for status, rel_path, data, _, mode in pending:
        print(f"  [{status}] {rel_path} ({len(data)} bytes, mode {mode})")

    if args.dry_run:
        print("Dry run complete; no changes pushed.")
        return

    tree_entries = []
    for status, rel_path, data, sha, mode in pending:
        remote = remote_blobs.get(rel_path)
        if remote is not None and remote[0] == sha:
            blob_sha = sha
        else:
            b64 = base64.b64encode(data).decode("ascii")
            blob = gh_api(
                gh,
                f"repos/{args.repo}/git/blobs",
                method="POST",
                payload={"content": b64, "encoding": "base64"},
            )
            blob_sha = blob["sha"]
        tree_entries.append({"path": rel_path, "mode": mode, "type": "blob", "sha": blob_sha})

    new_tree = gh_api(
        gh,
        f"repos/{args.repo}/git/trees",
        method="POST",
        payload={"base_tree": base_tree_sha, "tree": tree_entries},
    )
    new_commit = gh_api(
        gh,
        f"repos/{args.repo}/git/commits",
        method="POST",
        payload={"message": args.message, "tree": new_tree["sha"], "parents": [head_sha]},
    )
    gh_api(
        gh,
        f"repos/{args.repo}/git/refs/heads/{args.branch}",
        method="PATCH",
        payload={"sha": new_commit["sha"]},
    )

    print(f"Synced {len(pending)} file(s) -> https://github.com/{args.repo}/commit/{new_commit['sha']}")


if __name__ == "__main__":
    main()
