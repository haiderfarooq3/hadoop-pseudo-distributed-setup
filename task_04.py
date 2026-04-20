#!/usr/bin/env python3
"""Lab 02 — Task 04: Verify Java Installation (Step 5)
PDF step: Open Command Prompt, run  java -version
macOS is identical (same JVM invocation).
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
    return run("java -version")


if __name__ == "__main__":
    sys.exit(main())
