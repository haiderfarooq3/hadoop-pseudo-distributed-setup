#!/usr/bin/env python3
"""Lab 02 — Task 01: Install JDK
PDF (Windows) step: Download & run Oracle JDK 8 Windows x64 installer.
macOS adaptation: JDK is installed via Homebrew. JDK 11 (modern Hadoop-compatible)
is already present at /opt/homebrew/opt/openjdk@11. No Oracle license flow needed.
Equivalent install (already done):
  brew install openjdk@11
Verify the installation path.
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
    rc |= run("ls -la /opt/homebrew/opt/openjdk@11")
    rc |= run('echo "---"')
    rc |= run("/opt/homebrew/opt/openjdk@11/bin/java -version")
    return rc


if __name__ == "__main__":
    sys.exit(main())
