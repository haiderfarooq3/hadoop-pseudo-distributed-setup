#!/usr/bin/env python3
"""Lab 02 — Task 02: Set JAVA_HOME environment variable
PDF (Windows) step: This PC -> Advanced System Settings -> Environment Variables
  Variable name:  JAVA_HOME
  Variable value: C:\\Program Files\\Java\\jdk1.8.0_XXX
macOS adaptation: shell-level export (add to ~/.zshrc for persistence).
On macOS with Homebrew, the "installation directory" is /opt/homebrew/opt/openjdk@11.
"""
import os
import subprocess
import sys

os.environ["JAVA_HOME"] = "/opt/homebrew/opt/openjdk@11"


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run('echo "JAVA_HOME set to: $JAVA_HOME"')
    rc |= run('echo "---"')
    rc |= run('echo "Contents of $JAVA_HOME:"')
    rc |= run('ls "$JAVA_HOME"')
    return rc


if __name__ == "__main__":
    sys.exit(main())
