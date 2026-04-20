#!/usr/bin/env python3
"""Lab 02 — Task 03: Update PATH variable
PDF (Windows) step: Edit Path under System variables, add %JAVA_HOME%\\bin.
macOS adaptation: prepend $JAVA_HOME/bin to PATH via export.
"""
import os
import subprocess
import sys

os.environ["JAVA_HOME"] = "/opt/homebrew/opt/openjdk@11"
os.environ["PATH"] = f"{os.environ['JAVA_HOME']}/bin:{os.environ.get('PATH', '')}"


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run('echo "PATH updated. $JAVA_HOME/bin contents:"')
    rc |= run('ls "$JAVA_HOME/bin" | head -20')
    rc |= run('echo "---"')
    rc |= run('echo "which java: $(which java)"')
    return rc


if __name__ == "__main__":
    sys.exit(main())
