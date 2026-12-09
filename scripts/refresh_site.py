#!/usr/bin/env python3
"""Refresh the explicitly allowed public site files from the sibling project."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
PUBLIC_FILES = (
    "index.html",
    "site.css",
    "site.js",
    "replay.js",
    "replay.css",
    "delay-demo.html",
    "delay-demo.js",
    "delay-demo.css",
    ".nojekyll",
    "assets/replay-data.json",
    "assets/mujoco-scene.json",
    "assets/social-preview-3d-v1.jpg",
    "assets/social-preview-mujoco-v2.jpg",
    "vendor/three/three.module.js",
    "vendor/three/three.core.js",
    "vendor/three/OrbitControls.js",
    "vendor/three/LICENSE",
    "vendor/three/README.txt",
    "assets/project-results.json",
    "assets/tracking-preview.gif",
    "assets/tracking-preview.png",
    "assets/controller-comparison.png",
    "assets/controller-comparison.pdf",
    "assets/delay-demo/comparison.json",
    "assets/delay-demo/export-validation.json",
    "assets/delay-demo/corruption-checks.json",
    "assets/delay-demo/offline.html",
    "assets/delay-demo/smooth_lane_change.xml",
    "assets/delay-demo/speed_weave.xml",
)
TEAM_REPOSITORY = "https://github.com/DhruvBisla/drone-vehicle-following"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT.parent / "final_project",
                        help="Team project checkout (default: sibling final_project)")
    parser.add_argument("--check", action="store_true",
                        help="Check for differences without writing files")
    args = parser.parse_args()
    source = args.source.resolve()
    if source == ROOT:
        parser.error("Source must be the separate team project checkout")

    # Validate/read the complete allowlist before modifying the mirror. This never
    # copies arbitrary docs, raw experiment directories, paper drafts, or a vault.
    content = {}
    for relative in PUBLIC_FILES:
        path = source / "docs" / relative
        if path.is_symlink() or not path.is_file():
            parser.error(f"Required public source is missing or a symlink: {relative}")
        content[relative] = path.read_bytes()
    results = json.loads(content["assets/project-results.json"])
    if results.get("schema_version") != 1 or not isinstance(results.get("results"), list):
        parser.error("Expected schema_version 1 and a results array")
    if results.get("paper_url") is not None:
        parser.error("Paper publication is paused; review the allowlist before exposing a PDF")
    demo = json.loads(content["assets/delay-demo/comparison.json"])
    if demo.get("kind") != "audited recorded CV/CTRV comparison" or len(demo.get("routes", [])) != 2:
        parser.error("Expected the audited two-route CV/CTRV comparison")
    for route in demo["routes"]:
        if set(route["runs"]) != {"current_cv", "causal_ctrv"}:
            parser.error("Expected the matched CV/CTRV pair")
        for run in route["runs"].values():
            if run.get("delay_s") != 0.2 or not run["checks"].get("command_event_mapping_passed"):
                parser.error("Expected verified 200 ms execution-delay recordings")

    env = dict(os.environ)
    env.pop("GIT_CONFIG_COUNT", None)
    revision = subprocess.check_output(
        ["git", "-C", str(source), "rev-parse", "HEAD"], env=env, text=True
    ).strip()
    changed_sources = subprocess.check_output(
        ["git", "-C", str(source), "status", "--porcelain", "--",
         *[f"docs/{relative}" for relative in PUBLIC_FILES]], env=env, text=True
    ).strip()
    provenance = {
        "team_repository": TEAM_REPOSITORY,
        "site_source_commit": revision,
        "site_source_files_dirty": bool(changed_sources),
        "recorded_numerical_source_commit": results.get("revision"),
        "files_sha256": {name: hashlib.sha256(data).hexdigest()
                         for name, data in content.items()},
    }
    content["SOURCE.json"] = (json.dumps(provenance, indent=2) + "\n").encode()
    different = [name for name, data in content.items()
                 if not (ROOT / name).is_file() or (ROOT / name).read_bytes() != data]
    if args.check:
        if different:
            print("Mirror differs: " + ", ".join(different))
            raise SystemExit(1)
        print(f"Mirror matches {len(PUBLIC_FILES)} public files at {revision[:12]}")
        return
    for name in different:
        path = ROOT / name
        if path.is_symlink():
            parser.error(f"Refusing to overwrite a symlink: {name}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content[name])
    print(f"Refreshed {len(different)} files from {revision[:12]}; README and scripts retained")


if __name__ == "__main__":
    main()
