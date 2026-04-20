#!/usr/bin/env python3
"""Lab 02 — Task 05: Download Hadoop Binary
PDF (Windows) step: Download hadoop-3.x.x.tar.gz from hadoop.apache.org/releases,
extract to C:\\hadoop\\hadoop-3.x.x.
macOS adaptation: installed via Homebrew (the Apache binary is repackaged in
/opt/homebrew/Cellar/hadoop/3.4.2/ with the "libexec" layout mirroring the tarball).
Equivalent install (already done):
  brew install hadoop
"""
import subprocess
import sys


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run('echo "Hadoop Cellar tree:"')
    rc |= run("ls -la /opt/homebrew/Cellar/hadoop/")
    rc |= run('echo "---"')
    rc |= run('echo "Installed libexec (== extracted hadoop-3.4.2/ root):"')
    rc |= run("ls /opt/homebrew/Cellar/hadoop/3.4.2/libexec/")
    rc |= run('echo "---"')
    rc |= run('echo "Version:"')
    rc |= run("/opt/homebrew/opt/hadoop/libexec/bin/hadoop version")
    return rc


if __name__ == "__main__":
    sys.exit(main())
