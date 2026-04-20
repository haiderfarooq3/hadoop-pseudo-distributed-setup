#!/usr/bin/env python3
"""Lab 02 — Task 07: Set HADOOP_HOME environment variable
PDF (Windows) step: System variables -> New
  Variable name:  HADOOP_HOME
  Variable value: C:\\hadoop\\hadoop-3.x.x
macOS adaptation: export HADOOP_HOME to the libexec root of the Homebrew cask,
which mirrors the Apache tarball layout (bin/, sbin/, etc/hadoop/, share/...).
"""
import os
import subprocess
import sys

os.environ["HADOOP_HOME"] = "/opt/homebrew/opt/hadoop/libexec"


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run('echo "HADOOP_HOME set to: $HADOOP_HOME"')
    rc |= run('echo "---"')
    rc |= run(
        'echo "Resolves to: $(readlink -f "$HADOOP_HOME" 2>/dev/null || '
        "python3 -c 'import os,sys;print(os.path.realpath(sys.argv[1]))' \"$HADOOP_HOME\")\""
    )
    rc |= run('echo "---"')
    rc |= run('ls "$HADOOP_HOME"')
    return rc


if __name__ == "__main__":
    sys.exit(main())
