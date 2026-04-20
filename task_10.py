#!/usr/bin/env python3
"""Lab 02 — Task 10: Configuration File 2 — core-site.xml
PDF step: Set fs.defaultFS to hdfs://localhost:9000.
macOS adaptation: same value, but also set hadoop.tmp.dir to a POSIX path.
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
    rc |= run(f'cp "{LAB_DIR}/core-site.xml" "{HCONF}/core-site.xml"')
    rc |= run('echo "Installed core-site.xml:"')
    rc |= run(f'cat "{HCONF}/core-site.xml"')
    return rc


if __name__ == "__main__":
    sys.exit(main())
