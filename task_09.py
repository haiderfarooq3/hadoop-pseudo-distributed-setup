#!/usr/bin/env python3
"""Lab 02 — Task 09: Configuration File 1 — hadoop-env.sh
PDF step (Windows): hadoop-env.cmd -> set JAVA_HOME=C:\\Program Files\\Java\\jdk1.8.0_XXX
macOS adaptation: hadoop-env.sh (shell flavor) uses the POSIX export form
pointing to the Homebrew OpenJDK 11 runtime. Homebrew already wrote this line,
so we just verify it.
"""
import subprocess
import sys


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    return run(
        "grep -n '^export JAVA_HOME' "
        "/opt/homebrew/Cellar/hadoop/3.4.2/libexec/etc/hadoop/hadoop-env.sh"
    )


if __name__ == "__main__":
    sys.exit(main())
