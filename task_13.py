#!/usr/bin/env python3
"""Lab 02 — Task 13: Configuration File 5 — yarn-site.xml
PDF step: yarn.nodemanager.aux-services=mapreduce_shuffle, env-whitelist of vars.
macOS: identical configuration (no platform differences).
"""
import subprocess
import sys

LAB_DIR = "/Users/haider/University/Bda Lab/Missing work/i221943_lab02"
HCONF = "/opt/homebrew/Cellar/hadoop/3.4.2/libexec/etc/hadoop"


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run(f'cp "{LAB_DIR}/yarn-site.xml" "{HCONF}/yarn-site.xml"')
    rc |= run('echo "Installed yarn-site.xml:"')
    rc |= run(f'cat "{HCONF}/yarn-site.xml"')
    return rc


if __name__ == "__main__":
    sys.exit(main())
