#!/usr/bin/env python3
import contextlib
import io
import json
import os
import sys

def run_cli(args):
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        try:
            from edbdeploy.cli import EDBDeploymentCLI
            EDBDeploymentCLI(args).execute()
        except SystemExit as exc:
            if exc.code not in (0, None):
                raise
    return buffer.getvalue()


def ensure_json_specs(cloud, reference_architecture=None):
    args = [cloud, "specs"]
    if reference_architecture:
        args.extend(["--reference-architecture", reference_architecture])
    data = json.loads(run_cli(args))
    if not isinstance(data, dict) or not data:
        raise AssertionError(f"{cloud} specs output is empty")
    return data


def main():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if repo_root not in sys.path:
        sys.path.insert(0, repo_root)
    os.chdir(repo_root)

    version = run_cli(["--version"]).strip()
    if not version:
        raise AssertionError("Version output is empty")

    ensure_json_specs("aws")
    ensure_json_specs("azure")
    ensure_json_specs("gcloud")
    ensure_json_specs("baremetal", "EDB-RA-2")
    ensure_json_specs("virtualbox", "EDB-RA-1")

    print(f"Smoke test passed for edb-deployment {version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
