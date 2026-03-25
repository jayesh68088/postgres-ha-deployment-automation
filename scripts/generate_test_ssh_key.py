#!/usr/bin/env python3
import argparse
import os
import stat
import subprocess
import sys
from pathlib import Path


def build_parser():
    parser = argparse.ArgumentParser(
        description="Generate an ephemeral SSH key pair for functional tests."
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite an existing generated key pair.",
    )
    return parser


def main():
    args = build_parser().parse_args()
    root = Path(__file__).resolve().parents[1]
    output_dir = root / "tests" / "data" / "generated"
    output_dir.mkdir(parents=True, exist_ok=True)

    private_key = output_dir / "test_id_rsa"
    public_key = output_dir / "test_id_rsa.pub"

    if private_key.exists() or public_key.exists():
        if not args.force:
            print(private_key)
            return 0
        private_key.unlink(missing_ok=True)
        public_key.unlink(missing_ok=True)

    command = [
        "ssh-keygen",
        "-q",
        "-t",
        "rsa",
        "-b",
        "4096",
        "-N",
        "",
        "-C",
        "generated-functional-test-key",
        "-f",
        os.fspath(private_key),
    ]
    try:
        subprocess.run(command, check=True)
    except FileNotFoundError:
        print("ssh-keygen is required to generate test fixtures.", file=sys.stderr)
        return 1

    private_key.chmod(stat.S_IRUSR | stat.S_IWUSR)
    public_key.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(private_key)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
