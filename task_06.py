#!/usr/bin/env python3
"""Lab 02 — Task 06: Download Windows Native Binaries (winutils.exe, hadoop.dll)
PDF step: Download winutils.exe and hadoop.dll from github.com/cdarlint/winutils
and place into C:\\hadoop\\hadoop-3.x.x\\bin.
macOS status: NOT APPLICABLE.
  Hadoop runs natively on macOS/Linux (POSIX). winutils.exe and hadoop.dll are
  Windows-only shims that emulate the Hadoop native methods Apache assumes on
  POSIX. No macOS equivalent is needed and none should be installed.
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
    rc |= run('echo "N/A on macOS — winutils.exe / hadoop.dll are Windows-only shims."')
    rc |= run('echo "Hadoop ships native POSIX binaries already:"')
    rc |= run("ls /opt/homebrew/Cellar/hadoop/3.4.2/libexec/bin")
    rc |= run('echo "---"')
    rc |= run('echo "Native lib directory:"')
    rc |= run("ls /opt/homebrew/Cellar/hadoop/3.4.2/libexec/lib/native/ 2>&1 | head -20")
    return rc


if __name__ == "__main__":
    sys.exit(main())
